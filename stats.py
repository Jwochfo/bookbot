def get_num_words(text):
    list_of_words = text.split()
    num_of_words = len(list_of_words)
    return num_of_words

def get_num_of_characters(text):
    
    string_of_lowered_words = text.lower()
    dictionary_of_characters = {}
        

    for x in string_of_lowered_words:
            
        if x not in dictionary_of_characters:
            dictionary_of_characters[x] = 1
        else:
            dictionary_of_characters[x] += 1
      
    return dictionary_of_characters

def sort_on(items):
    return items["num"]

def sort_list(input_dictionary):

    tmp_list = []

    for character in input_dictionary:
        tmp_dict = {}
        tmp_dict["char"] = character
        tmp_dict["num"] = input_dictionary[character]
        tmp_list.append(tmp_dict)
    
    tmp_list.sort(reverse=True, key=sort_on)

    return tmp_list
