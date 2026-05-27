class Student:
    def __init__(self, student_id, name, max_credit_hours):
        self.student_id = student_id
        self.name = name
        self.max_credit_hours = max_credit_hours
        self.enrolled_courses = []

    @property
    def current_credits(self):
        return sum(course.credit_hours for course in self.enrolled_courses)

    def can_enroll(self, course):
        return self.current_credits + course.credit_hours <= self.max_credit_hours

    def enroll(self, course):
        if course not in self.enrolled_courses and self.can_enroll(course):
            self.enrolled_courses.append(course)
            return True
        return False

    def drop_course(self, course):
        if course in self.enrolled_courses:
            self.enrolled_courses.remove(course)
            return True
        return False


class Course:
    def __init__(self, course_id, course_name, credit_hours, capacity):
        self.course_id = course_id
        self.course_name = course_name
        self.credit_hours = credit_hours
        self.capacity = capacity
        self.enrolled_students = []

    def is_full(self):
        return len(self.enrolled_students) >= self.capacity

    def add_student(self, student):
        if not self.is_full() and student not in self.enrolled_students:
            self.enrolled_students.append(student)
            return True
        return False

    def remove_student(self, student):
        if student in self.enrolled_students:
            self.enrolled_students.remove(student)
            return True
        return False

    def course_status(self):
        if self.is_full():
            return "Full"
        return f"Available ({self.capacity - len(self.enrolled_students)} seats left)"


class RegistrationSystem:
    def __init__(self):
        self.students = []
        self.courses = []

    def register_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

    def enroll_student_in_course(self, student, course):

        if course.is_full():
            print("Course is full")
            return

        if not student.can_enroll(course):
            print("Credit limit exceeded")
            return

        if course in student.enrolled_courses:
            print("Student already enrolled")
            return

        student.enroll(course)
        course.add_student(student)

        print("Enrollment successful")

    def drop_student_from_course(self, student, course):

        if course not in student.enrolled_courses:
            print("Student is not enrolled in this course")
            return

        student.drop_course(course)
        course.remove_student(student)

        print("Course dropped successfully")

    def show_course_info(self, course):
        print(f"\nCourse: {course.course_name}")
        print(f"Credits: {course.credit_hours}")
        print(f"Status: {course.course_status()}")

        print("Enrolled Students:")
        if course.enrolled_students:
            for student in course.enrolled_students:
                print(f"- {student.name}")
        else:
            print("No students enrolled")


# Example Usage
s1 = Student(1, "Alice", 18)
s2 = Student(2, "Bob", 18)

c1 = Course("CS101", "Intro to Programming", 3, 2)

system = RegistrationSystem()

system.register_student(s1)
system.register_student(s2)

system.add_course(c1)

# Enroll students
system.enroll_student_in_course(s1, c1)
system.enroll_student_in_course(s2, c1)

# Try enrolling another student
s3 = Student(3, "Charlie", 18)
system.enroll_student_in_course(s3, c1)

# Show course info
system.show_course_info(c1)

# Drop course
system.drop_student_from_course(s1, c1)

# Show updated course info
system.show_course_info(c1)

# Student credits
print(f"\n{s1.name} Current Credits: {s1.current_credits}")