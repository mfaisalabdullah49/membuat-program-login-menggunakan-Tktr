for i in range(0,9):
    for j in range(0,i,+1):
        print("*",end="")
    print()

    # i i=0 j = range( 0,1) --> [0], j = 0, cetak bitng sekalli ---> *
    
    # i i= 1 j = range( 0,2) --> [0,1], j = 0, cetak bitng sekalli ---> *
    # i i= 1 j = range( 0,2) --> [0,1], j = 1, cetak bitng sekalli ---> *
    
    # i i= 2 j = range( 0,3) --> [0,1,2], j = 1, cetak bitng sekalli ---> *
    # i i= 2 j = range( 0,3) --> [0,1,2], j = 1, cetak bitng sekalli ---> *
    # i i= 2 j = range( 0,3) --> [0,1,2], j = 1, cetak bitng sekalli ---> *
    
    # i i= 3 j = range( 0,4) --> [0,1,2,3], j = 1, cetak bitng sekalli ---> *
    # i i= 3 j = range( 0,4) --> [0,1.2,3], j = 1, cetak bitng sekalli ---> *
    # i i= 3 j = range( 0,4) --> [0,1,2,3], j = 1, cetak bitng sekalli ---> *
    # i i= 3 j = range( 0,4) --> [0,1,2,3], j = 1, cetak bitng sekalli ---> *
    
    # i i= 4 j = range( 0,5) --> [0,1,2,3,4], j = 1, cetak bitng sekalli ---> *
    # i i= 4 j = range( 0,5) --> [0,1,2,3,4], j = 1, cetak bitng sekalli ---> *
    # i i= 4 j = range( 0,5) --> [0,1,2,3,4], j = 1, cetak bitng sekalli ---> *
    # i i= 4 j = range( 0,5) --> [0,1,2,3,4], j = 1, cetak bitng sekalli ---> *
    # i i= 4 j = range( 0,5) --> [0,1,2,3,4], j = 1, cetak bitng sekalli ---> *
  