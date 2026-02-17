def commonality(*animal_lists): # * allows you to have any number of parameters
    if len(animal_lists) == 0:
        return set() # returns empty set

    common_animals = set(animal_lists[0]) # takes the first animal_list passed in, converts to set, and assigns to common_animals

    for i in range(1, len(animal_lists)):
        set_i = set(animal_lists[i])
        common_animals = common_animals.intersection(set_i)
    
    return common_animals

if __name__ == "__main__":
    dense_forest = ["howler monkey", "sloth", "chipmunk", "toucan", "leafcutter ant", "sloth", "tarantula", "pit viper"]
    cave = ["pit viper", "bat", "leafcutter ant", "pit viper", "tarantula", "tadpole"]
    volcano = ["tarantula", "parrot", "pit viper", "leafcutter ant", "tarantula", "grasshopper"]

    common_animals = commonality(dense_forest, cave, volcano)

    assert common_animals == {'leafcutter ant', 'tarantula', 'pit viper'}
    print("Passed all tests.")