import { useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'

function DeleteCourse({ token }) {
  const { courseId } = useParams()
  const navigate = useNavigate()

  const [message, setMessage] = useState('')
  const [deleting, setDeleting] = useState(false)

  const handleDelete = async () => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this course?'
    )

    if (!confirmed) return

    setDeleting(true)
    setMessage('')

    try {
      const response = await  fetch(`${import.meta.env.VITE_API_BASE_URL}/courses/${courseId}`,
        {
          method: 'DELETE',
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      )

      if (!response.ok) {
        throw new Error('Failed to delete course')
      }

      navigate('/courses')

    } catch (error) {
      setMessage(error.message)
      setDeleting(false)
    }
  }

  return (
    <main>
      <h2>Delete Course</h2>

      <p>Are you sure you want to delete this course?</p>

      {message && <p role="alert">{message}</p>}

      <button
        type="button"
        onClick={handleDelete}
        disabled={deleting}
      >
        {deleting ? 'Deleting...' : 'Delete Course'}
      </button>

      <button
        type="button"
        onClick={() => navigate('/courses')}
        disabled={deleting}
      >
        Cancel
      </button>
    </main>
  )
}

export default DeleteCourse