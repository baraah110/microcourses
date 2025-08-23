def get_modules_summary(course):
    return [{"module":m.title, "lessons_count":m.lessons.count()}for m in course.modules.all()]