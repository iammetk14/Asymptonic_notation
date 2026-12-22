def linear_search(items, target):
    """Return (index of target -1, or numbers of checks made.)"""
    checks=0
    for i in range(len(items)):
        checks=checks+1
        if items[i]==target:
            return i, checks
    return -1,checks

scores=[3,7,4,2,8,1,5,9,6]
n=len(scores)
print("list:",scores,"n=",n)
all_checks=[]
for target in scores:
    index, checks=linear_search(scores, target)
    all_checks.append(checks)
    print(f"Search {target} found at index {index} after {checks} checks.")
missing= int(input("Pick a number that is not in this list:"))
index, missing_checks=linear_search(scores, missing)
print(f"search {missing}:index {index} (not in list) after {missing_checks} checks")
print()
print("Best case:",min(all_checks),"check(s)(target is first)  ->Theta(0)")
print("Worst case:", max(all_checks +[missing_checks]),"checks(target last OR missing)->Theta(n)")
average=len(all_checks)//2
print("Average:",average,"checks(every positon equally likely) (n+1)//2",(n+1)//2)
print("For very input: at most n checks-> O(n); at last 1 check ->Omega(1)")
