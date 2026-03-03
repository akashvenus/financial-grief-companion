import { BrowserRouter, Routes, Route, Navigate } from 'react-router'
import Nav from './components/Nav'
import TriagePage from './pages/TriagePage'
import DocumentsPage from './pages/DocumentsPage'

export default function App() {
  return (
    <BrowserRouter>
      <Nav />
      <Routes>
        <Route path="/"          element={<Navigate to="/triage" replace />} />
        <Route path="/triage"    element={<TriagePage />} />
        <Route path="/documents" element={<DocumentsPage />} />
      </Routes>
    </BrowserRouter>
  )
}