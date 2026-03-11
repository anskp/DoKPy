import axios from "axios";
import { useState } from "react";

export default function GeneratorForm() {
  const [prompt, setPrompt] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const generate = async () => {
    if (!prompt.trim()) {
      setError("Please enter a document topic");
      return;
    }

    setIsLoading(true);
    setError(null);

    try {
      const res = await axios.post(
        "http://localhost:8000/generate",
        { prompt },
        { responseType: "blob" }
      );

      // Create a download link for the PDF
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const a = document.createElement("a");
      a.href = url;
      a.download = "document.pdf";
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (err) {
      console.error("Error generating PDF:", err);
      setError("Failed to generate PDF. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow-md">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">AI PDF Generator</h2>
      
      <div className="mb-4">
        <label htmlFor="prompt" className="block text-sm font-medium text-gray-700 mb-1">
          Document Topic
        </label>
        <textarea
          id="prompt"
          placeholder="Enter document topic (e.g., 'Generate a blockchain architecture report')"
          className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          rows="3"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
        />
      </div>

      {error && (
        <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-md">
          {error}
        </div>
      )}

      <button
        onClick={generate}
        disabled={isLoading}
        className={`w-full py-2 px-4 rounded-md text-white font-medium ${
          isLoading 
            ? "bg-gray-400 cursor-not-allowed" 
            : "bg-blue-600 hover:bg-blue-700"
        }`}
      >
        {isLoading ? "Generating..." : "Generate PDF"}
      </button>

      <div className="mt-4 text-sm text-gray-600">
        <p>Examples:</p>
        <ul className="list-disc pl-5 mt-1">
          <li>"Cross-chain identity architecture"</li>
          <li>"Blockchain consensus mechanisms"</li>
          <li>"Web application security best practices"</li>
        </ul>
      </div>
    </div>
  );
}