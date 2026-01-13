'''
4. You have a list of blacklisted domains. Write a Python program using a lambda
function to filter a list of emails and return only the ones that are considered spam
those that match any domain in the blacklist.
emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net',
‘shyam.kumar@workcorp.com’]
blacklist = ('@hooya.com', '@malware.net')
'''
emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net', 'shyam.kumar@workcorp.com']
blacklist = ('@hooya.com', '@malware.net')


email_blacklisted= list(filter(lambda x:x.endswith("@hooya.com") or x.endswith("@malware.net"),emails))
print(email_blacklisted)