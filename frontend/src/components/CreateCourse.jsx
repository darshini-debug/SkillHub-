import { useState } from 'react'

function CreateCourse({ token }) {
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [instructor, setInstructor] = useState('')
  const [price, setPrice] = useState('')
  const [message, setMessage] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    setMessage('')

    if (!token) {
      setMessage('Please log in to create a course.')
      return
    }

    try {
      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/courses`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          title,
          description,
          instructor,
          price: Number(price)
        })
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          typeof data.detail === 'string'
            ? data.detail
            : 'Failed to create course'
        )
      }

      setMessage('Course created successfully!')
      setTitle('')
      setDescription('')
      setInstructor('')
      setPrice('')

    } catch (error) {
      setMessage(error.message)
    }
  }

  return (
    <main>
      <h2>Create a Course</h2>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Course title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          minLength={3}
          required
        />

        <textarea
          placeholder="Course description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          minLength={10}
          required
        />

        <input
          type="text"
          placeholder="Instructor name"
          value={instructor}
          onChange={(e) => setInstructor(e.target.value)}
          minLength={2}
          required
        />

        <input
          type="number"
          placeholder="Price"
          value={price}
          onChange={(e) => setPrice(e.target.value)}
          min="0"
          step="0.01"
          required
        />

        <button type="submit">Create Course</button>
      </form>

      {message && <p role="status">{message}</p>}
    </main>
  )
}

export default CreateCourse