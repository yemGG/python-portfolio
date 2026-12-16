library = []
taken_books = []

while True:

    print("What would you want to do? (Write help for command list)")
    x = input()

    if x == "add book" or x == "-a":
        print('''"book's name", "book's number", "book's category", "book's placement", "book's author", "book's publishment year"''')

        a = input().split(",")
        b = list()
        for i in a:
            b.append(i.strip())

        if (len(b) == 6):
            try:
                b[1] = int(b[1])
                b[5] = int(b[5])
                library.append(b)
                print("{} has added to the system".format(b[0]))
                continue
            except:
                print("Can not add book to the system. Improper parameter(s).")
                continue

        else:
            print("Can not add book to the system. Missing parameter(s).")
            continue

    elif x == "list books" or x == "-l":

        if len(library) == 0:
            print("There are no books in the system.")
            continue
        else:
            for i in library:
                print(i[0], i[1])
            continue

    elif x == "list books before/after year" or x == "-ly":
        print('"year", "before" / "after"')
        d = input()
        if len(d.split(",")) != 2:
            print("Can not list book(s). Missing parameter(s).")
            continue
        try:
            yil = int(d.split(",")[0].strip())
            ab = d.split(",")[1].strip()
            templist = list()
            if ab == "before":
                for i in library:
                    if int(i[5]) < yil:
                        print(i[0], i[1])
                        templist.append(i)
                if len(templist) == 0:
                    print("There are no books that is published before {} in the system.".format(yil))

            elif ab == "after":
                for i in library:
                    if int(i[5]) > yil:
                        print(i[0], i[1])
                        templist.append(i)
                if len(templist) == 0:
                    print("There are no books that is published after {} in the system.".format(yil))
                        
            else:
                print("Can not list book(s). Improper input.")
                continue
        except:
            print("Can not list book(s). Improper input.")
            continue

    elif x == "list an author's books" or x == "-la":
        print('''"author's name"''')
        an = input()

        if an == "":
            print("Can not list book(s). Missing parameter(s).")
            continue
        templist2 = list()
        for i in library:
            if i[4] == an:
                print(i[0], i[1])
                templist2.append(i)
        if len(templist2) == 0:
            print("There are no books by this author in this system.")
            
    elif x == "take book" or x == "-t":
        print('''"book's name"/ "book's number", "id of the people who take it"''')
        tb = input()
        if len(tb.split(",")) != 2:
            print("Can not give book. Missing parameter(s).")
            continue
        
        tbb = tb.split(",")[0].strip()
        tbid = tb.split(",")[1].strip()

        try:
            tbid = int(tbid)
        except:
            print("Can not give book. Improper parameter(s).")
            continue

        try:
            tbb = int(tbb)
            if len(library) < tbb or tbb < 1:
                print("Can not give book. There is no book like this in this system.")
                continue

            temptb = []
            for i,j,k in taken_books:
                temptb.append(j)
            if tbb in temptb:
                print("Can not give book. Someone has already taken it.")
                continue

            for i,j,k,l,m,n in library:
                if int(j) == int(tbb):
                    taken_books.append([i,j,tbid])
                    print("{} has given with no problem.".format(i))
                    continue


        except:
            temptb2 = []
            for i,j,k,l,m,n in library:
                temptb2.append(i)
            if tbb not in temptb2:
                print("Can not give book. There is no book like this in this system.")
                continue
            temptb3 = []
            for i,j,k in taken_books:
                temptb3.append(i)
            if tbb in temptb3:
                print("Can not give book. Someone has already taken it.")
                continue

            for i,j,k,l,m,n in library:
                if i == tbb:
                    taken_books.append([i,j,tbid])
                    print("{} has given with no problem.".format(i))
                    continue

    elif x == "return book" or x == "-r":
        print('''"book's name" / "book's number"''')
        rb = input().strip()
        if rb == "":
            print("Can not return book(s). Missing parameter(s)")
            continue

        try:
            rb = int(rb)
            temprb = list()
            for i,j,k,l,m,n in library:
                temprb.append(j)
            if rb not in temprb:
                print("Can not return book. There is no book like this in this system.")
                continue
            temprb2 = list()
            for i,j,k in taken_books:
                temprb2.append(j)
            if rb not in temprb2:
                print("Can not return book. It has not been taken by anyone.")
                continue
            rbindex = temprb2.index(rb)
            taken_books.pop(rbindex)
            print("{} has been returned.".format(library[rb-1][0]))
            continue

        except:
            temprb3 = list()
            for i in library:
                temprb3.append(i[0])
            if rb not in temprb3:
                print("Can not return book. There is no book like this in this system.")
                continue
            temprb4 = list()
            for i in taken_books:
                temprb4.append(i[0])
            if rb not in temprb4:
                print("Can not return book. It has not been taken by anyone.")
                continue
            rbindex2 = temprb4.index(rb)
            taken_books.pop(rbindex2)
            rbindex3 = temprb3.index(rb)
            print("{} has been returned.".format(library[rbindex3][0]))
            continue

    elif x == "find book" or x == "-f":
        print('''"book's name" / "book's number"''')
        fb = input()
        if fb == "":
            print("Can not find book. Missing parameter(s).")
            continue

        tempfb_bname = []
        tempfb_bnum = []
        tempfb_bcat = []
        tempfb_bplace = []
        tempfb_bauth = []

        for i,j,k,l,m,n in library:
            tempfb_bname.append(i)
            tempfb_bnum.append(j)
            tempfb_bcat.append(k)
            tempfb_bplace.append(l)
            tempfb_bauth.append(m)

        temptaken_bnum = []
        temptaken_bname= []

        for i,j,k in taken_books:
            temptaken_bname.append(i)
            temptaken_bnum.append(j)

        if fb.isnumeric():
            fb = int(fb)
            if fb not in tempfb_bnum:
                print("Can not find book. There is no book like this in this system.")
                continue
            elif fb in temptaken_bnum:
                print("book has taken {} {} {} {} {}".format(tempfb_bname[fb-1], tempfb_bnum[fb-1], tempfb_bcat[fb-1], tempfb_bplace[fb-1], tempfb_bauth[fb-1]))
                continue
            else:
                print("book has not taken {} {} {} {} {}".format(tempfb_bname[fb-1], tempfb_bnum[fb-1], tempfb_bcat[fb-1], tempfb_bplace[fb-1], tempfb_bauth[fb-1]))
                continue
        
        if fb not in tempfb_bname:
            print("Can not find book. There is no book like this in this system.")
            continue
        elif fb in temptaken_bname:
            fbindex = tempfb_bname.index(fb)
            print("book has taken {} {} {} {} {}".format(tempfb_bname[fbindex], tempfb_bnum[fbindex], tempfb_bcat[fbindex], tempfb_bplace[fbindex], tempfb_bauth[fbindex]))
            continue
        else:
            fbindex = tempfb_bname.index(fb)
            print("book has not taken {} {} {} {} {}".format(tempfb_bname[fbindex], tempfb_bnum[fbindex], tempfb_bcat[fbindex], tempfb_bplace[fbindex], tempfb_bauth[fbindex]))

    elif x == "list taken books" or x == "-lt":
        if len(taken_books) == 0:
            print("No one has taken books :(")
            continue
        else:
            for i,j,k in taken_books:
                print(i,j,k)

    elif x == "-q" or x == "quit":
        print("See you later :)")
        break

    elif x == "":
        continue

    elif x == "help" or x == "-h":
        print("""add book	| -a |	adds a new book to the system
find book	| -f |	this command finds a book at the system
list an author's books	| -la |	finds the books of an author which are in the system
take book	| -t |	give a book to someone
return book	| -r |	returns a book which have taken by someone
list books	| -l |	lists every book in the system
list taken books	| -lt |	lists every taken book in the system
list books before/after year	| -ly |	lists every book in the system with given dates
help	| -h |	prints all commands and their descriptions
quit	| -q |	quits program
""")

    else:
        print("You have entered a command that does not exist. Write ‘help’ to get to know commands.")
        continue