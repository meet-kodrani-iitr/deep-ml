def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    m,n = len(movies),len(taste)
    ans = []
    for j in range(m):
        c = 0
        for i in range(n):
            c+=movies[j][i]*taste[i]
        ans.append(c)
    return ans
