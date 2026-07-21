function NutritionCard({ result }) {
  if (!result) return null;

  return (
    <div className="card">
      <h2>Nutrition Result</h2>

      <p><strong>Food:</strong> {result.food}</p>
      <p><strong>Calories:</strong> {result.calories}</p>
      <p><strong>Protein:</strong> {result.protein} g</p>
      <p><strong>Carbs:</strong> {result.carbs} g</p>
      <p><strong>Fat:</strong> {result.fat} g</p>
    </div>
  );
}

export default NutritionCard;
