export default function ResultDisplay({ result }) {
  return (
    <div style={{ marginTop: "1rem" }}>
      {result !== null ? (
        <h2>Result: {result}</h2>
      ) : (
        <h2>No calculation performed yet.</h2>
      )}
    </div>
  );
}
