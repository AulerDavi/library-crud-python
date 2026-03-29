class Publisher:
    def __init__(self, publisherCode: int, companyName: str, contactName: str,
                 phone: str):
        self.publisherCode = publisherCode
        self.companyName = companyName
        self.contactName = contactName
        self.phone = phone

    def setPublisherCode(self, publisherCode):
        self.publisherCode = publisherCode
    def getPublisherCode(self):
        return self.publisherCode
    def setCompanyName(self, companyName):
        self.companyName = companyName
    def getCompanyName(self):
        return self.companyName
    def setContactName(self, contactName):
        self.contactName = contactName
    def getContactName(self):
        return self.contactName
    def setPhone(self, phone):
        self.phone = phone
    def getPhone(self):
        return self.phone

    def __str__(self):
        return (f'Code: {self.publisherCode} | Company name: {self.companyName} '
                f'| Contact: {self.contactName} | Phone: {self.phone}')


class Book:
    def __init__(self, bookCode: int, bookTitle: str, isbnCode: str,
                 publisher: Publisher):
        self.bookCode = bookCode
        self.bookTitle = bookTitle
        self.isbnCode = isbnCode
        self.publisher = publisher

    def setBookCode(self, bookCode):
        self.bookCode = bookCode
    def getBookCode(self):
        return self.bookCode
    def setBookTitle(self, bookTitle):
        self.bookTitle = bookTitle
    def getBookTitle(self):
        return self.bookTitle
    def setIsbnCode(self, isbnCode):
        self.isbnCode = isbnCode
    def getIsbnCode(self):
        return self.isbnCode
    def setPublisher(self, publisher):
        self.publisher = publisher
    def getPublisher(self):
        return self.publisher

    def __str__(self):
        return (f'Code: {self.bookCode} | Book title: {self.bookTitle}'
                f' | ISBN code: {self.isbnCode} | Publisher: {self.publisher.getCompanyName()}')


publishers = []
books = []


def isEmpty(itemList: list):
    if not itemList:
        print('\nThere are no items in this section.\n')
        return True
    return False

def registerPublisher(publishers: list):
    publisherCode_ = input('\nEnter the code: ')
    try:
        intPublisherCode_ = int(publisherCode_)
    except ValueError:
        print('\nThe code must be an integer.\n')
        return
    repeatedCode = False
    for publisher in publishers:
        if publisher.getPublisherCode() == intPublisherCode_:
            print(f'\nThis code already belongs to publisher "{publisher.getCompanyName()}"\n')
            repeatedCode = True
            break
    if repeatedCode:
        return
    companyName_ = input('Enter the company name: ')
    contactName_ = input('Enter the contact name: ')
    phone_ = input('Enter the phone number: ')
    publisher = Publisher(intPublisherCode_, companyName_, contactName_, phone_)
    publishers.append(publisher)
    print('\nPublisher successfully registered.\n')

def registerBook(publishers: list, books: list):
    if not publishers:
        print('\nYou cannot register a book because there are no publishers '
              'registered.\n')
        return
    bookCode_ = input('\nEnter the code: ')
    try:
        intBookCode_ = int(bookCode_)
    except ValueError:
        print('\nThe code must be an integer.\n')
        return
    repeatedCode = False
    for book in books:
        if intBookCode_ == book.getBookCode():
            print(f'\nThis code already belongs to the book "{book.getBookTitle()}"\n')
            repeatedCode = True
            break
    if repeatedCode:
        return
    bookTitle_ = input('Enter the book title: ')
    isbnCode_ = input('Enter the ISBN code: ')
    print('\nThis is the list of publishers: ')
    for publisher in publishers:
        print(f'Code: {publisher.getPublisherCode()} | Company name: '
              f'{publisher.getCompanyName()}')
    publisher_ = input('\nEnter the publisher code for the book: ')
    try:
        intPublisher_ = int(publisher_)
    except ValueError:
        print('\nThe publisher code must be an integer.\n')
        return
    foundPublisher = None
    for publisher in publishers:
        if intPublisher_ == publisher.getPublisherCode():
            foundPublisher = publisher
            break
    if foundPublisher is None:
        print('\nThe publisher code is invalid.\n')
        return
    book = Book(intBookCode_, bookTitle_, isbnCode_, foundPublisher)
    books.append(book)
    print('\nBook successfully registered.\n')

def searchPublisher(publishers: list):
    if isEmpty(publishers):
        return
    publisherToFind = input('\nEnter the publisher company name: ')
    for item in publishers:
        if item.getCompanyName().lower() == publisherToFind.lower():
            print('\nPublisher found:')
            print(item)
            print('')
            return
    print('\nPublisher not found.\n')

def searchBook(books: list):
    if isEmpty(books):
        return
    bookToFind = input('\nEnter the book title: ')
    for item in books:
        if item.getBookTitle().lower() == bookToFind.lower():
            print('\nBook found:')
            print(f'{item}\n')
            return
    print('\nBook not found.\n')

def editPublisher(publishers: list):
    if isEmpty(publishers):
        return
    publisherCode = input('\nEnter the code: ')
    try:
        intEditPublisher = int(publisherCode)
    except ValueError:
        print('\nThe code must be an integer.\n')
        return
    found = False
    for publisher in publishers:
        if publisher.getPublisherCode() == intEditPublisher:
            found = True
            print('\nLeave blank if you do not want to change the field.')
            newCompanyName = input('Enter the new company name: ')
            if newCompanyName != '':
                publisher.setCompanyName(newCompanyName)
            newContactName = input('Enter the new contact name: ')
            if newContactName != '':
                publisher.setContactName(newContactName)
            newPhone = input('Enter the new phone number: ')
            if newPhone != '':
                publisher.setPhone(newPhone)
            print('\nPublisher successfully updated.\n')
            break
    if not found:
        print('\nNo publisher found.\n')
        return

def editBook(publishers: list, books: list):
    if isEmpty(books):
        return
    bookCode = input('\nEnter the code: ')
    try:
        intEditBook = int(bookCode)
    except ValueError:
        print('\nThe code must be an integer.\n')
        return
    found = False
    for book in books:
        if book.getBookCode() == intEditBook:
            found = True
            print('\nLeave blank if you do not want to change the field.')
            newTitle = input('Enter the new title: ')
            if newTitle != '':
                book.setBookTitle(newTitle)
            newIsbnCode = input('Enter the new ISBN code: ')
            if newIsbnCode != '':
                book.setIsbnCode(newIsbnCode)
            newPublisher = input('Enter the code of the new publisher: ')
            if newPublisher != '':
                try:
                    intNewPublisher = int(newPublisher)
                except ValueError:
                    print('\nThe code must be an integer.\n')
                    return
                foundPub = False
                for publisher in publishers:
                    if publisher.getPublisherCode() == intNewPublisher:
                        foundPub = True
                        book.setPublisher(publisher)
                        break
                if not foundPub:
                    print('\nThe publisher was not found.\n')
                    return
            print('\nBook successfully updated.\n')
            break
    if not found:
        print('\nNo book found.\n')
        return

def deletePublisher(publishers: list, books: list):
    if isEmpty(publishers):
        return
    publisherCode = input('\nEnter the code: ')
    try:
        intPublisherCode = int(publisherCode)
    except ValueError:
        print('\nThe code must be an integer.\n')
        return
    for publisher in publishers:
        if publisher.getPublisherCode() == intPublisherCode:
            for book in books:
                if publisher == book.getPublisher():
                    print('\nIt will not be possible to remove this publisher because '
                          f'the book "{book.getBookTitle()}" is associated with it.\n')
                    return
            publishers.remove(publisher)
            print(f'\nPublisher "{publisher.getCompanyName()}" successfully deleted.\n')
            return
    print('\nNo publisher found.\n')

def deleteBook(books: list):
    if isEmpty(books):
        return
    bookCode = input('\nEnter the code: ')
    try:
        intBookCode = int(bookCode)
    except ValueError:
        print('\nThe code must be an integer.\n')
        return
    for book in books:
        if book.getBookCode() == intBookCode:
            books.remove(book)
            print(f'\nBook "{book.getBookTitle()}" successfully deleted.\n')
            return
    print('\nNo book found.\n')

def listPublishers(publishers: list):
    if isEmpty(publishers):
        return
    print('\nPUBLISHERS LIST:\n')
    for publisher in publishers:
        print(publisher)
    print('')

def listBooks(books: list):
    if isEmpty(books):
        return
    print('\nBOOKS LIST:\n')
    for book in books:
        print(book)
    print('')


while True:
    print('=~' * 10, 'MENU', '~=' * 10)
    entry = input
    (
        '[1] - Register publisher | [2] - Register book\n'
        '[3] - Search publisher | [4] - Search book\n'
        '[5] - Edit publisher | [6] - Edit book\n'
        '[7] - Delete publisher | [8] - Delete book\n'
        '[9] - List publishers | [10] - List books\n'
        '[0] - Exit\nEnter your option: '
    )
    try:
        intEntry = int(entry)
    except ValueError:
        print('\nEnter an integer to choose an option.\n')
        continue

    if intEntry == 1:
        registerPublisher(publishers)

    elif intEntry == 2:
        registerBook(publishers, books)

    elif intEntry == 3:
        searchPublisher(publishers)

    elif intEntry == 4:
        searchBook(books)

    elif intEntry == 5:
        editPublisher(publishers)

    elif intEntry == 6:
        editBook(publishers, books)

    elif intEntry == 7:
        deletePublisher(publishers, books)

    elif intEntry == 8:
        deleteBook(books)

    elif intEntry == 9:
        listPublishers(publishers)

    elif intEntry == 10:
        listBooks(books)

    elif intEntry == 0:
        print('\nPROGRAM CLOSED.')
        break

    else:
        print('\nEnter a valid option.\n')
