def distance(strand_a, strand_b):
    if len(strand_a) == len(strand_b):
        count = 0
        for ch1, ch2 in zip(strand_a, strand_b):
            if ch1 != ch2:
                count += 1
    else:
        raise ValueError("Strands must be of equal length.")
        
    return count