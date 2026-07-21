import { useState } from "react";
import SearchForm from "./components/SearchForm";
import NutritionCard from "./components/NutritionCard";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="container">
      <h1>🍎 AI Food Nutrition Analyzer</h1>

      <SearchForm setResult={setResult} />

      {result && <NutritionCard result={result} />}
    </div>
  );
}

export default App;