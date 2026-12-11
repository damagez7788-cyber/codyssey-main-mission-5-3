"""파일 내용을 추적하지 않는 메모리 커밋 메타데이터 저장소."""
from dataclasses import dataclass
from datetime import datetime,timezone
from algorithms import merge_sort,topological,shortest_path,all_ancestors

@dataclass(frozen=True)
class Commit:
    hash:str
    message:str
    author:str
    timestamp:str
    parents:tuple[str,...]

class Repository:
    def __init__(self,user):
        self.user=user;self.branch='main';self.branches={'main':None};self.commits={}
        self.children={};self.adjacency={};self.keyword_index={};self.author_index={};self.counter=0
    @property
    def head(self):return self.branches[self.branch]
    def create_branch(self,name):
        """현재 HEAD를 가리키는 새 이름을 등록합니다. 중복은 ValueError입니다."""
        if name in self.branches:raise ValueError(f'Branch already exists: {name}')
        self.branches[name]=self.head
    def switch(self,name):
        """등록된 브랜치로 이동합니다. 없는 이름은 ValueError입니다."""
        if name not in self.branches:raise ValueError(f'Unknown branch: {name}')
        self.branch=name
    def commit(self,message,extra_parent=None):
        """이미 존재하는 커밋만 부모로 연결해 순환을 막고 세션 연번으로 유일성을 보장한다."""
        parents=[]
        if self.head is not None:parents.append(self.head)
        if extra_parent is not None and extra_parent not in parents:
            self.require_commit(extra_parent);parents.append(extra_parent)
        self.counter+=1;h=f'{self.counter:012x}'
        item=Commit(h,message,self.user,datetime.now(timezone.utc).isoformat(timespec='microseconds'),tuple(parents))
        self.commits[h]=item;self.children[h]=[];self.adjacency[h]=[]
        for parent in parents:
            self.children[parent].append(h);self.adjacency[parent].append(h);self.adjacency[h].append(parent)
        for token in set(message.lower().split()):self.keyword_index.setdefault(token,[]).append(h)
        self.author_index.setdefault(self.user,[]).append(h);self.branches[self.branch]=h;return item
    def merge(self,branch):
        if branch not in self.branches:raise ValueError(f'Unknown branch: {branch}')
        other=self.branches[branch]
        if other is None:raise ValueError('Branch has no commits')
        return self.commit(f'Merge {branch} into {self.branch}',other)
    def require_commit(self,h):
        if h not in self.commits:raise ValueError(f'Unknown commit: {h}')
    def log(self,sort_by=None):
        """기본 위상 순서 또는 지정한 표시 순서로 모든 커밋을 반환합니다."""
        if sort_by is None:return [self.commits[h] for h in topological(self.commits,self.children)]
        if sort_by=='date':return merge_sort(list(self.commits.values()),lambda c:c.timestamp)
        if sort_by=='author':return merge_sort(list(self.commits.values()),lambda c:c.author)
        raise ValueError('Invalid args')
    def path(self,start,end):
        """두 커밋의 최단 무방향 경로를 반환합니다. ID 존재를 먼저 확인합니다."""
        self.require_commit(start);self.require_commit(end);return shortest_path(self.adjacency,start,end)
    def ancestors(self,h):self.require_commit(h);return [self.commits[x] for x in all_ancestors(self.commits,h)]
    def search(self,text,author=False):
        """인덱스로 후보만 찾아 전체 커밋을 순회하지 않는다."""
        index=self.author_index if author else self.keyword_index
        return [self.commits[h] for h in index.get(text if author else text.lower(),[])]
