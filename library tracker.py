# =====Library Book's tracker======
Books=[]
title=input("Enter Book's Title:")
author=input("Enter Book's Author:")
pages=int(input("Enter no of pages:"))
story=int(input("Enter story rating:"))
writing=int(input("Enter writing rating:"))
characters=int(input("Enter characters rating:"))
ending=int(input("Enter Ending rating:"))

book={
    "Title":title,
    "Author":author,
    "Pages":pages,
    "Rating":{
          "Story":story,
          "Writing":writing,
          "Characters":characters,
           "Ending":ending
           }

}

Books.append(book)
print(Books)


def cal_avg():
    marks=book['Rating']
    total=sum(marks.values())
    Average=total/len(marks)
    print("Average Rating:",Average)
    return Average

def cal_grade(Average):
    if Average>=9:
        print("Excellent rating")
    elif Average>=8:
        print("Good rating")
    elif Average>=7:
        print("Average rating")
    elif Average<=6:
        print("Poor rating")


def cal_total():
    marks=book['Rating']
    total=sum(marks.values())
    print("Total Rating:",total)
    return total

def cal_best():
    marks=book['Rating']
    Best=max(marks,key=marks.get)
    worst=min(marks,key=marks.get)
    print("Best Rating:",Best,marks[Best])
    print("worst Rating:",worst,marks[worst])

def cal_per(total):
    marks=book["Rating"]
    total=sum(marks.values())
    per=total/40
    percentage=per*100
    print("Percentage:",percentage)

def  cal_report():
    print("#====Library Books Rating=====")
    print("Book Title:",title)
    print("Author Name:",author)
    avg=cal_avg()
    cal_grade(avg)
    total=cal_total()
    cal_per(total)
    cal_best()
cal_report()