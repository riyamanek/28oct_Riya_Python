'''<p>Extend 'fest_feedback.py' with a word count. Remove the characters . , ! ? from `feedback`
 using `replace()`, split it into words with `split()`, and build a dictionary `word_freq` of word
 counts. Print only the words that appear 2 or more times, with their counts. Make sure your text
 repeats at least 3 words.</p>
'''

feedback = """the college fest was amazing and the decorations were beautiful
the food was tasty and the music was wonderful
the dance performance was energetic and the crowd was happy
the games were exciting and the prizes were attractive
the volunteers were helpful and the event was well organized"""

clean_feedback=feedback.replace('.','').replace(',','').replace('!','').replace('?','')
words=clean_feedback.split()
word_freq={}
for word in words:
    if word in word_freq:
        word_freq[word]+=1
    else:
        word_freq[word]=1
for word,count in word_freq.items():
    if count>=2:
        print(word,":",count)            