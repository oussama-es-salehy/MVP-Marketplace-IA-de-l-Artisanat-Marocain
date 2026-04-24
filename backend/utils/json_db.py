import json
import os
import uuid
from datetime import datetime

class JsonQuery:
    def __init__(self, data, model_class):
        self._data = data
        self._model_class = model_class

    def filter(self, **kwargs):
        filtered = []
        for item in self._data:
            match = True
            for key, value in kwargs.items():
                if '__' in key:
                    field, op = key.split('__', 1)
                    item_val = item.get(field)
                    if op == 'lte':
                        if not (item_val is not None and item_val <= value): match = False
                    elif op == 'gte':
                        if not (item_val is not None and item_val >= value): match = False
                    elif op == 'lt':
                        if not (item_val is not None and item_val < value): match = False
                    elif op == 'gt':
                        if not (item_val is not None and item_val > value): match = False
                    elif op == 'in':
                        if not (item_val in value): match = False
                    elif op == 'icontains':
                        if not (item_val is not None and str(value).lower() in str(item_val).lower()): match = False
                    else:
                        # Fallback to direct match if op not implemented
                        if item_val != value: match = False
                else:
                    if item.get(key) != value:
                        match = False
                
                if not match:
                    break
                    
            if match:
                filtered.append(item)
        return JsonQuery(filtered, self._model_class)

    def first(self):
        if not self._data:
            return None
        return self._model_class(**self._data[0])

    def all(self):
        return [self._model_class(**item) for item in self._data]

    def __iter__(self):
        for item in self._data:
            yield self._model_class(**item)

    def __len__(self):
        return len(self._data)
    
    def count(self):
        return len(self._data)

class BaseModel:
    _collection = None
    _data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data')

    def __init__(self, **kwargs):
        # Convert _id to id if coming from mongo or just use id
        if '_id' in kwargs and 'id' not in kwargs:
            kwargs['id'] = str(kwargs.pop('_id'))
            
        for key, value in kwargs.items():
            setattr(self, key, value)
            
        if not hasattr(self, 'id'):
            self.id = str(uuid.uuid4())
        
        # Ensure default dates if not provided
        if not hasattr(self, 'created_at'):
            self.created_at = datetime.utcnow().isoformat()
        if not hasattr(self, 'updated_at'):
            self.updated_at = datetime.utcnow().isoformat()

    @classmethod
    def _get_file_path(cls):
        if not os.path.exists(cls._data_dir):
            os.makedirs(cls._data_dir)
        return os.path.join(cls._data_dir, f"{cls._collection}.json")

    @classmethod
    def _load_all(cls):
        path = cls._get_file_path()
        if not os.path.exists(path):
            return []
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    @classmethod
    def objects(cls, **kwargs):
        all_data = cls._load_all()
        query = JsonQuery(all_data, cls)
        if kwargs:
            return query.filter(**kwargs)
        return query

    def save(self):
        all_data = self._load_all()
        self.updated_at = datetime.utcnow().isoformat()
        
        data_dict = self.to_dict()
        
        # Check if exists
        found = False
        for i, item in enumerate(all_data):
            if item.get('id') == self.id:
                all_data[i] = data_dict
                found = True
                break
        
        if not found:
            all_data.append(data_dict)
            
        with open(self._get_file_path(), 'w', encoding='utf-8') as f:
            json.dump(all_data, f, indent=4)
        return self

    def delete(self):
        all_data = self._load_all()
        new_data = [item for item in all_data if item.get('id') != self.id]
        with open(self._get_file_path(), 'w', encoding='utf-8') as f:
            json.dump(new_data, f, indent=4)

    def to_dict(self):
        data = {}
        for k, v in self.__dict__.items():
            if k.startswith('_'):
                continue
            if isinstance(v, BaseModel):
                data[k] = v.id # Store only ID for references to mimic mongoengine
            elif isinstance(v, list):
                data[k] = [item.id if isinstance(item, BaseModel) else item for item in v]
            elif isinstance(v, datetime):
                data[k] = v.isoformat()
            else:
                data[k] = v
        return data
