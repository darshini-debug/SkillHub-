import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'

function Courses({token}) {
    console.log('Courses token available:', Boolean(token))

    const [courses, setCourses] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState('')
    const [search, setSearch] = useState('')

    useEffect(() => {
        fetch('${import.meta.env.VITE_API_BASE_URL}/courses')
            .then(response => {
                if (!response.ok) {
                    throw new Error('Failed to fetch courses')
                }
                return response.json()
            })
            .then(data => {
                setCourses(data)
                setLoading(false)
            })
            .catch(err => {
                setError(err.message)
                setLoading(false)
            })
    }, [])

    return (
        <main>
            <h2>Available Courses</h2>
            <p>Authentication: {token ? 'Logged In' : 'Not Logged In'}</p>
             <div className="course-search">
                <input
                    type="text"
                    placeholder="🔍 Search courses by title..."
                    value={search}
                    onChange={(e) =>
                        setSearch(e.target.value)}
                />
            </div>
            {loading && <p>Loading courses...</p>}

            {error && <p style={{color: 'red'}}>{error}</p>}

            {!loading && !error && courses.length === 0 && (
                <p>No courses available.</p>
            )}
            {!loading && !error && courses.length > 0 &&
                  !courses.some(course =>
                    course.title.toLowerCase().includes(search.toLowerCase().trim())
                  ) && (
                    <p>No matching courses found for "{search}".</p>
                )}

           {!loading && !error && courses
                .filter(course =>
                    course.title.toLowerCase().includes(search.toLowerCase().trim())
                )
                .map(course => (
                <div key={course.id} className="course-card">
                    <h3>{course.title}</h3>
                    <p>{course.description}</p>
                    <p><strong>Instructor:</strong> {course.instructor}</p>
                    <p><strong>Price:</strong> ₹{course.price}</p>

                    {token && (
                        <div>
                            <Link
                                to={`/edit-course/${course.id}`}
                                className="edit-course-link"
                            >
                                Edit Course
                            </Link>

                            <Link
                                to={`/courses/delete/${course.id}`}
                                className="delete-course-link"
                            >
                                Delete Course
                            </Link>
                        </div>
                    )}
                </div>
            ))}


        </main>
    )
}
export default Courses