def vowels_consonants(str):
    vowels = []
    consonants = []

    for char in str:
        if (char in "aeiouAEIOU"):
            vowels.append(char)
        else:
            consonants.append(char)
    
    return (vowels, consonants)

def count_vowels(word): # case insensitive (need for quiz)

    vowel_count = 0
    for char in word:
        if char.lower() in "aeiou":
            vowel_count += 1

    return vowel_count

def count_odds(nums):

    odd_count = 0

    for n in nums:
        if (n % 2 != 0):
            odd_count += 1

    return odd_count

if __name__ == "__main__":
    assert vowels_consonants("") == ([], [])
    assert vowels_consonants("aeaAR") == (["a", "e", "a", "A"], ["R"])
    assert vowels_consonants("abcd") == (["a"], ["b", "c", "d"])

    print("Passed all tests")