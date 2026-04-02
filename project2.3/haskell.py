-- Define an infinite list of all positive integers
infiniteList = [1..]

-- Only take the first 10 elements
-- Haskell doesn't crash because it only evaluates what is needed
main = do
    print (take 10 infiniteList)