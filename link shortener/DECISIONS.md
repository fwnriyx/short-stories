Firstly, I started with a simple dictionary.


```python
import random
import string

shortened_links = {}

def scramble(full_link, length = 12) :
    characters = string.ascii_letters + string.digits
    
    # random.choices() picks 'k' characters with replacement and returns a list
    # "".join() merges the list back into a single string
    scrambled = ''.join(random.choices(characters, k=length))
    return short.ly/{scrambled}

# def resolve(shortened_links):
#     while short_link in shortened_links:
        
def resolve(code)

def shorten(full_link):
    short_link = scramble(full_link)
    while short_link in shortened_links:
        short_link = scramble(full_link)
    shortened_links[short_link] = full_link
    return short_link


full_link = input("Enter the link you would like to shorten: ")
short_link = shorten(full_link)
print(f"Shortened link: {short_link}")
```

which raised a few problems/things to solve in the future:
2 people may have the same link, is that okay?
what if the link leads nowhere?
what should happen if a user gives a non-existing code?
if i stop and rerun the code all the links disappear



part 2:
Basic error handling:

How do I check if the links are valid? Can I make it as cheap as possible in terms of time complexity?
What do I return when theres an error?
Try and except vs None vs Error string 

for error string, ure still returning a string. so theres still an output, hence it can be confused with a valid entry, so u wouldnt prefer that here. example:
```python
def shorten(url):
    if not valid(url):
        return "Invalid URL"
    ...
    return code
```

for none, lets say u run into an error because of the input, u'll have to trace it all the way back to where the None value was created. example:

```python
code = shorten("asdf")
print("Your link: https://sho.rt/" + code)   # TypeError, but far from the cause
```

try and except is just very loud. it forces u to solve it right there and then. and also it cant be too broad. u need to know what kind of error ure looking out for/catching

301 vs 302
Choosing between a 301 and a 302 redirect for a link shortener depends on whether the short link's destination is fixed or subject to change.

Key Differences

• 301 (Permanent Redirect): Tells browsers and search engines that the short link points to the destination forever. Browsers aggressively cache 301 responses, meaning future clicks often skip your shortener server entirely and go straight to the destination.
• 302 (Temporary Redirect): Tells clients that the short link is only temporarily mapped to the destination. Browsers and search engines generally do not cache it, so every click hits your shortener server first.

When to Use a 301 Redirect

• Permanent destinations: Use this if the short URL will always point to the exact same long URL and will never change.
• Server load reduction: Because web browsers cache 301s, repeat visitors bypass your server, lowering bandwidth and response overhead.
• SEO value transfer: A 301 passes full link equity to the destination URL.
Drawback: If you need to update the destination URL later, browser-side caching means users who already visited the old link might keep seeing the old page.
