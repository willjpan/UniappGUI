from generator import generate_mark, generate_subjectid

class Subject:

    def gen_id(self):
        return generate_subjectid()

    def gen_mark(self):
        return generate_mark()

    @staticmethod
    def gen_grade(mark):
        if mark < 50:
            return "Z"
        elif 50 <= mark < 65:
            return "P"
        elif 65 <= mark < 75:
            return "C"
        elif 75 <= mark < 85:
            return "D"
        else:
            return "HD"

#if __name__ == "__main__":
    #sub = Subject()
    #sub.use()