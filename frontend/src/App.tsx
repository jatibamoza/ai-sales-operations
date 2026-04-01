import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'

function Placeholder() {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          AI-Powered Sales Operations
        </h1>
        <p className="text-lg text-gray-600">
          Intelligent lead matching, analysis, and routing for commercial property brokerage
        </p>
        <div className="mt-8 inline-flex items-center gap-2 px-4 py-2 bg-blue-100 text-blue-800 rounded-lg text-sm">
          Dashboard coming soon
        </div>
      </div>
    </div>
  )
}

function App() {
  return (
    <Router>
      <Routes>
        <Route path="*" element={<Placeholder />} />
      </Routes>
    </Router>
  )
}

export default App
