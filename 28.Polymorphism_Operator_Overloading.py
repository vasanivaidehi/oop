class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"'{self.title}' with {self.pages} pages"

    def __add__(self, other):
        return self.pages + other.pages
    
    def __sub__(self, other):
        return self.pages - other.pages
    
    def __mul__(self, other):
        return self.pages * other.pages

    def __eq__(self, other):
        return self.pages == other.pages

    def __lt__(self, other):
        return self.pages < other.pages
    
    def __gt__(self, other):
        return self.pages > other.pages
    
    def __neg__(self, other):
        return self.pages - other.pages

b1 = Book("Python Basics", 200)
b2 = Book("Advanced Python", 300)

print(f"Book 1: {b1}")        
print(f"Book 2: {b2}")        
print(f"Total Pages: {b1 + b2}")  
print(f"Total Pages: {b1 - b2}")
print(f"Total Pages: {b1 * b2}")
print(f"Are pages equal? {b1 == b2}") 
print(f"Is b1 shorter than b2? {b1 < b2}")
print(f"Is b1 shorter than b2? {b1 > b2}")
print(f"Is b1 shorter than b2? {b1 - b2}")
