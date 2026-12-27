def uses_only(word:str,available:str):
  word=word.lower()
  available=available.lower()
  for char in word:
    if char not in available:
      return False
  return True
def uses_all(word:str,available:str):
  word=word.lower()
  required=required.lower()
  for char in required:
    if char not in word:
      return False
  return True
def check_word(word:str,required:str):
  if len(word)<4:
    return False
  if not uses_all(work,required):
    return False
  if not uses_only(word,available):
    return False
  return True
def word_score(word:str,available:str,required:str):
  if not check_word(word,available,required):
    return 0
  score=1 if len(word)==4 else len(word)
  if uses_all(word,available):
    score+=7
  return score
available=input().strip()
required=input().strip()
n=int(input().strip())
total_score=0
score=0
for i in range (n):
  word=input().strip()
  pts=word_score(score,available,required)
  total_score+=pts
  print(f"{word} {pts}")
print(f"Total:{total_score}")