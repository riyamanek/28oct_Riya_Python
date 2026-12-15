'''<p>Finish 'fest_feedback.py' by wrapping the word counting in a function `analyse(text)` 
that prints total words, unique words and the top word for any text the user types with `input()`.
 Print 'No words found' for empty text. Test with an empty text, 'Great food, great music, great 
 crowd!' (top word: great, 3 times) and one comment of your own. Paste the outputs as a comment at
 the end of the file.</p>'''

def analyse(text):
   clean_feedback=text.replace('.','').replace(',','').replace('!','').replace('?','')
   words=clean_feedback.split()
   if len(words)==0:
      print("No words found")
   else:
      word_freq={}
      for word in words:
         if word in word_freq:
            word_freq[word]+=1
         else:
            word_freq[word]=1
     
      print("Total words:", len(words))
      print("Unique words:", len(word_freq))

      stop_words = ['the', 'and', 'was', 'a', 'is', 'to']

      highest = 0
      top_word = ""
      for word, count in word_freq.items():
            if word not in stop_words:
                if count > highest:
                    highest = count
                    top_word = word

      if top_word == "":
            print("Top word: No eligible word found")
      else:
            print("Top word:", top_word, "-", highest, "times")
            
     


text = input("Enter your feedback: ")

analyse(text)
