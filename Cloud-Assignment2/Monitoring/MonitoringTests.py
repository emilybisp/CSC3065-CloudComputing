import unittest
import requests
import logging
import datetime
import time
import sendEmail

log_file_name = f"test_results_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

logging.basicConfig(
    filename=log_file_name,
    level=logging.INFO,
    format="%(message)s"
)

class MonitoringTests(unittest.TestCase):

    '''
    wordcountURL = "http://wordcount.editor.qpc.qubcloud.uk";
    charcountURL = "http://charcount.editor.qpc.qubcloud.uk";
    vowelcountURL = "http://vowelcount.assignment2.qpc.qubcloud.uk";
    consonantcountURL = "http://consonantcount.assignment2.qpc.qubcloud.uk";
    symbolcountURL = "http://symbolcount.assignment2.qpc.qubcloud.uk";
    avgwordlengthURL = "http://avgwordlength.assignment2.qpc.qubcloud.uk";
    '''
    wordcountURL = "http://127.0.0.1/";
    charcountURL = "http://127.0.0.1/";
    vowelcountURL = "http://127.0.0.1/";
    consonantcountURL = "http://127.0.0.1/";
    symbolcountURL = "http://127.0.0.1/";
    avgwordlengthURL = "http://127.0.0.1/";

    '''
    funcList = [['Word Count',wordcountURL,'Hello Everyone',2],
                ['Character Count',charcountURL,'Hello Everyone',13],
                ['Vowel Count',vowelcountURL,'Hello Everyone',6],
                ['Consonant Count',consonantcountURL,'Hello Everyone',7],
                ['Symbol Count',symbolcountURL,'Hello, everyone!',3],
                ['Average Word Count',avgwordlengthURL,'Hello friends, how are you all?',4.0]]
    '''
    funcList = [['Word Count', wordcountURL, 'Hello Everyone', '6'],
                ['Character Count', charcountURL, 'Hello Everyone', '6'],
                ['Vowel Count', vowelcountURL, 'Hello Everyone', '6'],
                ['Consonant Count', consonantcountURL, 'Hello Everyone', '6'],
                ['Symbol Count', symbolcountURL, 'Hello, everyone!', '6'],
                ['Average Word Count', avgwordlengthURL, 'Hello friends, how are you all?', '10']]

    def noStringTest(self,name,url, allTestsPass):
        response = requests.get(url)
        data = response.json()
        try:
            self.assertTrue(data['error'])
            self.assertEqual(data['string'], "Missing parameters - must have a string")
            logging.info('Test for '+name+' with no parameters was successful\nOutput:'+str(data)+'\n')
        except AssertionError:
            allTestsPass[0] = False
            logging.info('Test for '+name+' with no parameters failed\nOutput:'+str(data)+'\n')

    def emptyStringTest(self,name,url, allTestsPass):
        response = requests.get(url+"?string=")
        data = response.json()
        try:
            self.assertFalse(data['error'])
            self.assertEqual(data['answer'], '0')
            logging.info('Test for '+name+' with empty string parameter was successful\nOutput:'+str(data)+'\n')
        except AssertionError:
            allTestsPass[0] = False
            logging.info('Test for '+name+' with empty string parameter failed\nOutput:'+str(data)+'\n')

    def validStringTest(self,name,url,teststr,expval, allTestsPass):
        response = requests.get(url+"?string="+teststr)
        data = response.json()
        try:
            self.assertFalse(data['error'])
            self.assertEqual(data['answer'], expval)
            logging.info('Test for '+name+' with valid string parameter was successful\nOutput:'+str(data)+'\n')
        except AssertionError:
            allTestsPass[0] = False
            logging.info('Test for '+name+' with valid string parameter failed\nOutput:'+str(data)+'\n')


    def test_all(self):
        allTestsPass = [True]
        for func in self.funcList:
            start_time = time.time()
            self.noStringTest(func[0],func[1], allTestsPass)
            self.emptyStringTest(func[0],func[1], allTestsPass)
            self.validStringTest(func[0],func[1],func[2],func[3], allTestsPass)
            duration = time.time() - start_time
            logging.info('Duration for '+func[0]+' test: '+str(duration)+'\n')
        return allTestsPass[0]



if __name__ == "__main__":
    monitoring_tests = MonitoringTests()
    allTestsPass = monitoring_tests.test_all()

    if allTestsPass:
        email_subject = "Test Results: All Tests Passed"
        email_body = "All tests passed successfully."
    else:
        email_subject = "Test Results: Some Tests Failed"
        email_body = "Some tests failed, check log for details."

    sendEmail.sendEmail(email_subject, email_body, log_file_name)
