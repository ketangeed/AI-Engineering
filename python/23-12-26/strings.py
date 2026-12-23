# Write a function word_count(sentence) that returns how many words are in a sentence

def word_count(sen):
    count = 0
    for i in sen.split():
        count += 1
    return count

s = word_count("i am vengence")
print(s)


# Write a function clean_names(csv_string) that takes something like "amit, neha , ravi", splits it on commas, strips extra spaces from each name, and returns them rejoined as "amit, neha, ravi" (hint: .split(","), then .strip() on each piece, then ", ".join(...)).