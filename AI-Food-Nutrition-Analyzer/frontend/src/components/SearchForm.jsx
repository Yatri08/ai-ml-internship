import { useState } from "react";
import API from "../services/api";

function SearchForm({ setResult }) {
  const [food, setFood] = useState("");
  const [quantity, setQuantity] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const res = await API.post("/analyze", {
        food,
        quantity: Number(quantity),
      });

      setResult(res.data);
    } catch (err) {
      alert("Backend connection failed");
      console.log(err);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Food Name"
        value={food}
        onChange={(e) => setFood(e.target.value)}
      />

      <input
        type="number"
        placeholder="Quantity (grams)"
        value={quantity}
        onChange={(e) => setQuantity(e.target.value)}
      />

      <button type="submit">
        Analyze
      </button>
    </form>
  );
}

export default SearchForm;
