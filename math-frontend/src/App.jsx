import { useState }  from "react";
import CalculatorForm from "./components/CalculatorForm.jsx"
import ResultDisplay from "./components/ResultDisplay.jsx"
import "./App.css"

function App(){
    const [ result, setResult] = useState(null);

    return (
    <div className="container">
      <div className="content">
        <h1>Math Calculator</h1>
        <CalculatorForm onResult={setResult} />
        <ResultDisplay result={result} />
      </div>
    </div>
  );
}

export default App;