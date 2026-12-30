import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'

function EditCourse({ token }) {
  const { courseId } = useParams()
  const navigate = useNavigate()

  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [instructor, setInstructor] = useState('')
  const [price, setPrice] = useState('')

  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [updating, setUpdating] = useState(false)

  // Fetch existing course details
  useEffect(() => {
    const fetchCourse = async () => {
      try {
        setLoading(true)
        setError('')

        if (!token) {
          throw new Error('Please log in to edit courses')
        }

        const response = await fetch(
          `${import.meta.env.VITE_API_BASE_URL}/courses/${courseId}`,
          {
            method: 'GET',
            headers: {
              Authorization: `Bearer ${token}`
            }
          }
        )

        if (response.status === 401) {
          throw new Error('Session expired. Please log in again.')
        }

        if (!response.ok) {
          throw new Error('Failed to fetch course details')
        }

        const data = await response.json()

        setTitle(data.title)
        setDescription(data.description)
        setInstructor(data.instructor)
        setPrice(data.price)

      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchCourse()
  }, [courseId, token])

  // Update existing course
  const handleUpdate = async (e) => {
    e.preventDefault()
    setMessage('')

    if (!token) {
      setMessage('Please log in to update courses')
      return
    }

    try {
      setUpdating(true)

      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/courses/${courseId}`,
        {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`
          },
          body: JSON.stringify({
            title,
            description,
            instructor,
            price: Number(price)
          })
        }
      )

      if (response.status === 401) {
        throw new Error('Session expired. Please log in again.')
      }

      if (!response.ok) {
        throw new Error('Failed to update course')
      }

      setMessage('Course updated successfully!')

      navigate('/courses')

    } catch (err) {
      setMessage(err.message)
    } finally {
      setUpdating(false)
    }
  }

  if (loading) {
    return <p>Loading course details...</p>
  }

  if (error) {
    return (
      <main>
        <h2>Edit Course</h2>
        <p role="alert" style={{ color: 'red' }}>
          {error}
        </p>
      </main>
    )
  }

  return (
    <main>
      <h2>Edit Course</h2>

      {message && (
        <p role="status">{message}</p>
      )}

      <form onSubmit={handleUpdate}>

        <label htmlFor="course-title">Course Title</label>
        <input
          id="course-title"
          type="text"
          placeholder="Course Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          minLength={3}
          required
        />

        <label htmlFor="course-description">
          Course Description
        </label>
        <textarea
          id="course-description"
          placeholder="Course Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          minLength={10}
          required
        />

        <label htmlFor="course-instructor">
          Instructor Name
        </label>
        <input
          id="course-instructor"
          type="text"
          placeholder="Instructor Name"
          value={instructor}
          onChange={(e) => setInstructor(e.target.value)}
          minLength={2}
          required
        />

        <label htmlFor="course-price">Course Price</label>
        <input
          id="course-price"
          type="number"
          placeholder="Course Price"
          value={price}
          onChange={(e) => setPrice(e.target.value)}
          min="0"
          step="0.01"
          required
        />

        <button type="submit" disabled={updating}>
          {updating ? 'Updating...' : 'Update Course'}
        </button>

      </form>
    </main>
  )
}

export default EditCourse