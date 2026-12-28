import { Routes, Route, Link,Navigate } from 'react-router-dom'
import Login from './components/Login'
import Register from './components/Register'
import Courses from './components/Courses.jsx'
import './App.css'
import { useState } from 'react'
import CreateCourse from './components/CreateCourse'
import EditCourse from './components/EditCourse'
import DeleteCourse from './components/DeleteCourse'
import ProtectedRoute from './components/ProtectedRoute'

function App() {
    const [token, setToken] = useState(null)

  return (
    <div className="app">
      <header>
        <h1>SkillHub</h1>
        <p>Learn new skills. Build your future.</p>

        <nav>
            <Link to="/">Home</Link>
          <Link to="/courses">Courses</Link>

          {token ? (
            <>
              <Link to="/create-course">Create Course</Link>

              <button
                type="button"
                onClick={() => setToken(null)}
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login">Login</Link>
              <Link to="/register">Register</Link>
            </>
          )}
        </nav>
      </header>

      <Routes>
        <Route
          path="/"
          element={
            <main>
              <h2>Welcome to SkillHub</h2>
              <p>Explore courses and improve your skills.</p>
            </main>
          }
        />

        <Route
              path="/courses"
               element={<Courses token={token} />}
                   />
        <Route path="/login" element={<Login setToken={setToken} />} />
        <Route path="/register" element={<Register />} />
          <Route
           path="/create-course"
           element={
           token ? <CreateCourse token={token} /> : <Navigate to="/login" replace />
         }
         />
          <Route
              path="/edit-course/:courseId"
              element={

                  <ProtectedRoute token={token}>
                  <EditCourse token={token} />
                </ProtectedRoute>
              }
            />
          <Route
              path="/courses/delete/:courseId"
              element={
                  <ProtectedRoute token={token}>
                    <DeleteCourse token={token} />
                  </ProtectedRoute>
                }
            />

      </Routes>
    </div>
  )
}

export default App