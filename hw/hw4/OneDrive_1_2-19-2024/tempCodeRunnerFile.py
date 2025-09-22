while current_node is not None:
            item = current_node.item
            #checks if the item is in the dict
            if item in count:
                count[item] += 1
                
                #removing duplicate at the end of the linked list
                if current_node == self._tail:
                    self._tail = prev_node
                    self._tail.link = None
                else:
                    #removing dups
                    prev_node.link = current_node.link #removes current_node
                    
                self._len -= 1
            else:
                count[item] = 0
            
            #updates variables
            prev_node = current_node
            current_node = current_node.link

        return count