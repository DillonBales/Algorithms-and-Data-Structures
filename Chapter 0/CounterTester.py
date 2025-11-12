import sys
from Counter import Counter

already_printed_error = False
def test(expected, given):
    """ Print the result of a test. """
    global already_printed_error
    if already_printed_error == False:
        linenum = sys._getframe(1).f_lineno # Get the caller’s line number.
        if expected == given:
            msg = "Test at line {0} ok.".format(linenum)
            print(msg)
        else:
            msg = ("\tTest at line {0} FAILED.".format(linenum))
            print(msg)
            print("\t\tExpected: "+ str(expected))
            print("\t\tGiven   : "+ str(given))
            print("\t\tTester only prints a single error per section - there may be more")
            already_printed_error = True

def test_suite():
    """ Run the suite of tests for code in this module (this file).
    """
    global already_printed_error
    #Add your tests here

    counter = Counter()  # make a fresh counter
    
    # Reset 
    test(0, counter.reset_count())

    # Test plus1
    test(1, counter.plus1())   
    test(2, counter.plus1())   

    # Test return_count
    test(2, counter.return_count())

    # Test set_count
    test(10, counter.set_count(10))
    test(10, counter.return_count())

    # Test reset_count again
    test(0, counter.reset_count())

    print("Ending tests")

test_suite()