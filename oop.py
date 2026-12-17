from procedural import records


class Student:
    def __init__(self, sid, scores):
        self.sid = sid
        self.scores = scores

    def average(self):
        return sum(self.scores) / len(self.scores)

    def status(self):
        return "PASSED" if self.average() >= 75 else "FAILED"


def print_summary(students):
    for s in students:
        print(f"{s.sid}: {s.average():.2f} - {s.status()}")
    class_avg = sum(s.average() for s in students) / len(students)
    print(f"Class average: {class_avg:.2f}")


if __name__ == "__main__":
    student_list = [Student(r[0], r[1:]) for r in records]
    print_summary(student_list)