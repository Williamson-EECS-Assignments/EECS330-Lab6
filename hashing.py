class HashTable:
    def __init__(this, m, h1: callable, h2: callable):
        this.m = m
        this.table = [None] * m # initialize the hash table with None
        this.h1 = h1 # primary hash function
        this.h2 = h2 # secondary hash function for double hashing

    # This is the implementation of the given hashing function:
    #       h(k, i) = (h1(k) + i h2(k)) mod m
    # We use two lambdas for h1 and h2 so that we can easily change the hash functions if needed
    def _hash(this, key, i):
        return (this.h1(key) + i * this.h2(key)) % this.m

    # This is the implementation of the hash insert function
    # it has collision resolution by open addressing using double hashing
    # using the above _hash function to calculate the index for insertion
    def insert(this, key):
        for i in range(this.m): # loop through the table size to find an empty slot
            j = this._hash(key, i) # calculate the hashed index, uses i for collision resolution
            if this.table[j] is None: # if the slot is empty:
                this.table[j] = key   # insert the key into the table
                return True      # return true to indicate successful insertion
        return False # if we loop through the entire table and find no empty slot, return false to indicate failure

    def search(this, key):
        for i in range(this.m): # loop through the table size to find the key
            j = this._hash(key, i) # calculate the hashed index, uses i for collision resolution same as we do for insert
            if this.table[j] is None: # if we encounter an empty slot:
                return None      # the key is not in the table; return none
            if this.table[j] == key:  # if we find the key:
                return j         # return the index where the key is found
        return None # if we loop through the entire table and do not find the key, return none

    # fit the formatting requierments for printing the hash table
    def __str__(this):
        pstring = "["
        for i, e in enumerate(this.table):
            if e is None:
                pstring += "NIL, "
            else:
                if i == this.m - 1: # if it's the last element, don't add a comma after it
                    pstring += f"{e}"
                else:
                    pstring += f"{e}, "
        return pstring + "]"

##################################################

def test1():
    # set up the information for the test
    m = 13                      # given table size
    h1 = lambda k: k % 13       # given h1 hash function
    h2 = lambda k: 1 + (k % 11) # given h2 hash function

    # create an hash table
    table = HashTable(m, h1, h2)
    table.insert(79) # insert 79 into the table
    table.insert(69) # insert 69 into the table
    table.insert(72) # insert 72 into the table
    table.insert(50) # insert 50 into the table
    table.insert(98) # insert 98 into the table
    table.insert(14) # insert 14 into the table

    print(table) # print the hash table to see the result of the insertions

    # find 14 and 66
    i14 = table.search(14) # search for 14 in the table
    i66 = table.search(66) # search for 66 in the table

    print(f"14 is found at index: {i14}") # print the index where 14 is found
    print(f"66 is found at index: {i66}") # print the index where 66 is found (should be None)

def test2():
    # set up the information for the test
    m = 7                       # given table size
    h1 = lambda k: k % 7        # given h1 hash function
    h2 = lambda k: 5 - (k % 5)  # given h2 hash function

    # create an hash table
    table = HashTable(m, h1, h2)
    table.insert(10)    # insert 10 into the table
    table.insert(82)    # insert 82 into the table
    table.insert(40)    # insert 40 into the table
    table.insert(35)    # insert 35 into the table
    table.insert(15)    # insert 15 into the table
    table.insert(21)    # insert 21 into the table
    table.insert(52)    # insert 52 into the table

    print(table) # print the hash table to see the result of the insertions

    # search for 52 and 11
    i52 = table.search(52) # search for 52 in the table
    i11 = table.search(11) # search for 11 in the table

    print(f"52 is found at index: {i52}") # print the index where 52 is found
    print(f"11 is found at index: {i11}") # print the index where 11 is found (should be None)

##################################################

def main():
    test1() # run the first test

    print("\n", "=" * 50, "\n") # print a line for better separation of test outputs

    test2() # run the second test

if __name__ == "__main__":
    main()