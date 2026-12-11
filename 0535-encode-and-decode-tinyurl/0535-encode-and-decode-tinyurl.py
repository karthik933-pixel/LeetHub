import random as r
class Codec:
    def __init__(self):
        self.hashtable={}
    def encode(self, longUrl):
        """Encodes a URL to a shortened URL.
        
        :type longUrl: str
        :rtype: str
        """
        rval=r.randint(10,97)
        code="A"+str(rval)+"/"+str(rval+2)
        shortUrl="http://tinyurl.com/"+code
        self.hashtable[code]=longUrl
        return shortUrl

    def decode(self, shortUrl):
        """Decodes a shortened URL to its original URL.
        
        :type shortUrl: str
        :rtype: str
        """
        c=(shortUrl[-1:-7:-1])[::-1]
        return self.hashtable[c]
        

# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(url))