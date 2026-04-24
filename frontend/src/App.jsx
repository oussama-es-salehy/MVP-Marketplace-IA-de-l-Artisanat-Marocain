import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { useState } from 'react';
import axios from 'axios';

// --- Simple Components ---
const Navbar = () => (
  <nav className="bg-primary text-white p-4 shadow-md">
    <div className="container mx-auto flex justify-between items-center">
      <Link to="/" className="text-2xl font-bold">Artisanat IA</Link>
      <div className="space-x-4">
        <Link to="/" className="hover:text-secondary">Catalogue</Link>
        <Link to="/artisan" className="hover:text-secondary">Espace Artisan</Link>
        <Link to="/admin" className="hover:text-secondary">Admin</Link>
      </div>
    </div>
  </nav>
);

const Home = () => {
  const [products, setProducts] = useState([
    { id: '1', name: 'Tapis Berbère', price: 1200, category: 'Tapis', image_url: 'https://images.unsplash.com/photo-1600166898405-da9535204843?auto=format&fit=crop&q=80&w=400' },
    { id: '2', name: 'Lampe en Cuivre', price: 450, category: 'Décoration', image_url: 'https://images.unsplash.com/photo-1513506003901-1e6a229e2d15?auto=format&fit=crop&q=80&w=400' },
  ]);

  return (
    <div className="container mx-auto p-8">
      <h1 className="text-4xl font-bold mb-8 text-primary-dark">Découvrez l'Artisanat Marocain</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {products.map(p => (
          <div key={p.id} className="bg-white rounded-lg shadow-lg overflow-hidden transform transition hover:scale-105">
            <div className="h-48 bg-gray-200">
               <img src={p.image_url} alt={p.name} className="w-full h-full object-cover" />
            </div>
            <div className="p-4">
              <h2 className="text-xl font-bold mb-2">{p.name}</h2>
              <p className="text-gray-600 mb-4">{p.category}</p>
              <div className="flex justify-between items-center">
                <span className="text-2xl font-bold text-primary">{p.price} DH</span>
                <button className="bg-secondary text-white px-4 py-2 rounded hover:bg-orange-600">Acheter</button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

const Artisan = () => {
  const [name, setName] = useState('');
  const [category, setCategory] = useState('');
  const [material, setMaterial] = useState('');
  const [generatedDesc, setGeneratedDesc] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleGenerate = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await axios.post('http://localhost:8000/ai/generate-description', {
        name, category, material
      });
      setGeneratedDesc(res.data);
    } catch (err) {
      alert("Erreur lors de la génération. Assurez-vous que le service IA (FastAPI) tourne sur le port 8000.");
    }
    setLoading(false);
  };

  return (
    <div className="container mx-auto p-8 max-w-2xl">
      <h1 className="text-3xl font-bold mb-8">Espace Artisan - Ajouter un Produit</h1>
      
      <form onSubmit={handleGenerate} className="bg-white p-6 rounded-lg shadow-md mb-8">
        <h2 className="text-xl font-bold mb-4 text-primary">1. Assistant IA de Description</h2>
        <div className="space-y-4">
          <div>
            <label className="block text-gray-700">Nom du produit</label>
            <input type="text" className="w-full border p-2 rounded" value={name} onChange={e => setName(e.target.value)} required placeholder="ex: Tapis Azilal" />
          </div>
          <div>
            <label className="block text-gray-700">Catégorie</label>
            <input type="text" className="w-full border p-2 rounded" value={category} onChange={e => setCategory(e.target.value)} required placeholder="ex: Tapis" />
          </div>
          <div>
            <label className="block text-gray-700">Matière principale</label>
            <input type="text" className="w-full border p-2 rounded" value={material} onChange={e => setMaterial(e.target.value)} placeholder="ex: Laine" />
          </div>
          <button type="submit" disabled={loading} className="w-full bg-primary text-white py-2 rounded hover:bg-primary-dark">
            {loading ? "Génération..." : "✨ Générer une description avec l'IA"}
          </button>
        </div>
      </form>

      {generatedDesc && (
        <div className="bg-orange-100 p-6 rounded-lg shadow-md border-l-4 border-secondary">
          <h2 className="text-xl font-bold mb-2">Résultat IA :</h2>
          <div className="mb-4">
            <h3 className="font-bold text-gray-800">Titre optimisé :</h3>
            <p className="bg-white p-2 rounded mt-1">{generatedDesc.title}</p>
          </div>
          <div>
            <h3 className="font-bold text-gray-800">Description vendeuse :</h3>
            <p className="bg-white p-2 rounded mt-1 text-gray-700">{generatedDesc.description}</p>
          </div>
          <button className="mt-4 bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700">
            Utiliser pour mon produit
          </button>
        </div>
      )}
    </div>
  );
};

const App = () => {
  return (
    <Router>
      <div className="min-h-screen bg-orange-50 flex flex-col">
        <Navbar />
        <main className="flex-grow">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/artisan" element={<Artisan />} />
            <Route path="/admin" element={<div className="p-8 text-center"><h1 className="text-2xl font-bold">Espace Admin (Work in Progress)</h1></div>} />
          </Routes>
        </main>
        <footer className="bg-gray-800 text-white p-4 text-center">
          <p>&copy; 2026 Marketplace IA - Artisanat Marocain. Projet MVP.</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
