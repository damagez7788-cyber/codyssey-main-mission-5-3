"""직접 구현한 안정 병합 정렬·위상 정렬·너비/깊이 우선 탐색."""
def merge_sort(items,key=lambda x:x):
    """평균/최악 O(n log n), 추가 공간 O(n), 동점에서 왼쪽 우선인 안정 정렬."""
    if len(items)<2:return list(items)
    middle=len(items)//2;left=merge_sort(items[:middle],key);right=merge_sort(items[middle:],key)
    i=j=0;result=[]
    while i<len(left) and j<len(right):
        if key(left[i])<=key(right[j]):result.append(left[i]);i+=1
        else:result.append(right[j]);j+=1
    result.extend(left[i:]);result.extend(right[j:]);return result

def topological(commits,children):
    """Kahn 알고리즘. 모든 브랜치의 부모가 자식보다 먼저. 준비 순서는 생성 순."""
    indegree={h:len(c.parents) for h,c in commits.items()}
    queue=[h for h in commits if indegree[h]==0];pos=0;result=[]
    while pos<len(queue):
        current=queue[pos];pos+=1;result.append(current)
        for child in children[current]:
            indegree[child]-=1
            if indegree[child]==0:queue.append(child)
    if len(result)!=len(commits):raise ValueError('Cycle detected')
    return result

def shortest_path(adjacency,start,end):
    """인접 해시를 사전순으로 방문하는 BFS. 같은 길이면 전체 경로 사전순 최소."""
    queue=[start];pos=0;previous={start:None}
    while pos<len(queue):
        current=queue[pos];pos+=1
        if current==end:
            path=[]
            while current is not None:path.append(current);current=previous[current]
            return path[::-1]
        for neighbor in merge_sort(adjacency[current]):
            if neighbor not in previous:previous[neighbor]=current;queue.append(neighbor)
    return None

def all_ancestors(commits,start):
    """스택 DFS로 모든 부모를 중복 없이 찾는다. 시작 커밋 자신은 제외."""
    visited=set();stack=list(commits[start].parents)
    while stack:
        current=stack.pop()
        if current in visited:continue
        visited.add(current);stack.extend(commits[current].parents)
    return merge_sort(list(visited))
