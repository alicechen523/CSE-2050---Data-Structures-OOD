#tests load factor
            load_factor = my_hashtable.get_loadfactor()
            self.assertTrue(0.1 <= load_factor <= 0.9)
            