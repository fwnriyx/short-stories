import random
import string
from urllib.parse import urlparse

shortened_links = {}

# Originally I returned the entire short link like short.ly/{code} but ngl i should just return the code cause the short.ly is constant, u can add that to the caller function
def scramble(length = 12) :
    characters = string.ascii_letters + string.digits
    
    # random.choices() picks 'k' characters with replacement and returns a list
    # "".join() merges the list back into a single string
    code = ''.join(random.choices(characters, k=length))
    # return f"short.ly/{code}"
    return code

'''
Not gonna remove my mistakes. Originally I thought that resolve was just to check whether the 
code existed in my dict. But its to reroute users, based on the code, to the actual website.
'''
# def resolve(code):
#     if code in shortened_links:
#         return shortened_links[code]
#     else:
#         return None

# rebuild
def resolve(code):
    # code = short_link.split("short.ly/", 1)[1]
    if code in shortened_links:
        # print(code)
        print("I'm a fatty bom bom")
        return shortened_links[code]
        # return (302, {"Location": shortened_links[code]})
    else:
        # return (404, {"Location": None})
        return None
        
def handle(code):
    full_link = resolve(code)
    # if full_link is not None:
    #     return (302, {"Location": full_link})=
    # else:
    #     return (404, {})
    if full_link is None:
        return (404, {})
    else:
        return (302, {"Location": full_link})
    
def shorten(full_link):
    parsed = urlparse(full_link)
    print(f'Scheme: {parsed.scheme}')
    if parsed.scheme not in ["http","https"]:
        raise ValueError("Invalid URL scheme. Only 'http' and 'https' are allowed.")
    elif not parsed.netloc:
        raise ValueError("The URL scheme is missing a location.")
    code = scramble()
    # ensure no repeats
    while code in shortened_links:
        #overwrite the code
        code = scramble()
    shortened_links[code] = full_link
    return code

urls = ["https:\\example.com",
        "http:\\a.com",
        "http:\\b.com",
        "http:\\c.com",
        "http;\\d.com",
        "javascript:alert(1)",
        "example.com",
        "http:\\",
        ""]


# full_link = input("Enter the link you would like to shorten: ")
for url in urls:
    try:
        code = shorten(url)
        # code = short_link.split("short.ly/", 1)[1]
        print(code)
        # full_link = resolve(code)
        result = handle(code)
        print(result)
    except ValueError as e:
        print(e)
no_link = handle("nope")
print(no_link)

print(shortened_links)