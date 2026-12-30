import { useState } from 'react'

function Register() {
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const handleRegister = async (e) => {
  e.preventDefault()

  try {
    const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/register`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          name: name,
          email: email,
          password: password
        })
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(
        typeof data.detail === 'string'
          ? data.detail
          : 'Registration failed. Please check your details.'
      )
      return
    }

    alert('Registration successful!')

    setName('')
    setEmail('')
    setPassword('')

  } catch (error) {
    console.error('Registration request failed:', error)
    alert('Unable to connect to the server.')
  }
}

  return (
    <div className="register-container">
      <h2>Register for SkillHub</h2>

      <form onSubmit={handleRegister}>
        <input
          type="text"
          placeholder="Enter your name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
        />

        <input
          type="email"
          placeholder="Enter your email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />

        <input
          type="password"
          placeholder="Create a password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          minLength={8}
          required
        />

        <button type="submit">Register</button>
      </form>
    </div>
  )
}

export default Register