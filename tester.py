
for i in range(1,5):
    for z in range(1,5):
        rowindex = i
        columnindex = z
        boxindex = (rowindex // 3) * 3 + (columnindex // 3)
        print(f' rowindex: {rowindex} \n colindex {columnindex} \n boxindex: {boxindex}\n')