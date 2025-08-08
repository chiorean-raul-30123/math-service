import { useState } from "react";

export default function CalculatorForm({ onResult }) {
  const [operation, setOperation] = useState("pow");

  const [inputs, setInputs] = useState({ base: "", exp: "", n: "" });


  const handleChange = (e) => {
    setInputs({ ...inputs, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    let input = {};
    if (operation === "pow") {
      input = { base: Number(inputs.base), exp: Number(inputs.exp) };
    } else {
      input = { n: Number(inputs.n) };
    }

    try {
      const response = await fetch("http://localhost:8000/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ operation, input })
      });

      if (!response.ok) {
        throw new Error("Eroare la calcul, incercati numere pozitive");
      }

      const data = await response.json();
      onResult(data.result);
    } catch (error) {
      alert("Eroare: " + error.message);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <label>Choose operation: </label>
      <select value={operation} onChange={(e) => setOperation(e.target.value)}>
        <option value="pow">Power</option>
        <option value="fact">Factorial</option>
        <option value="fib">Fibonacci</option>
      </select>

      {/* Câmpuri dinamice în funcție de operație */}
      {operation === "pow" && (
        <>
          <div>
            <input
              type="number"
              name="base"
              placeholder="Base"
              value={inputs.base}
              onChange={handleChange}
              required
            />
          </div>
          <div>
            <input
              type="number"
              name="exp"
              placeholder="Exponent"
              value={inputs.exp}
              onChange={handleChange}
              required
            />
          </div>
        </>
      )}

      {(operation === "fact" || operation === "fib") && (
        <div>
          <input
            type="number"
            name="n"
            placeholder="n"
            value={inputs.n}
            onChange={handleChange}
            required
          />
        </div>
      )}

      <button type="submit">Calculate</button>
    </form>
  );
}
