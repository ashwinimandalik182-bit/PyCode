# Create a class with the following attributes:Q2 Book
# • title
# • author
# • list of reviews
# And add methods to:
# • add a new review
# • count reviews
# • display all reviews


class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.review=[]

    def addNewReview(self,review):
        self.review.append(review)
        print("Review Added Successfully!!")

    def CountReview(self):
        return len(self.review)

    def displayAllReview(self):
        print("Book Title:",self.title)
        print("Author:",self.author)
        print("All Reviews:")

        for reviews in self.review:
            print("-",reviews)


b1=Book("Python Programming","John")
b2=Book("Java Programming","xyz")

b1.addNewReview("Very useful book")
b1.addNewReview("Easy to understand")
b1.addNewReview("Good for beginners")

print("Total Reviews:",b1.CountReview())

b1.displayAllReview()
