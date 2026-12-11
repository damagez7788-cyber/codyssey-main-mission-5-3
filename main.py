"""Mini Git REPL: python main.py."""
import shlex
from repository import Repository

def show(items):
    return '\n'.join(f'commit {c.hash} ({c.author}, {c.timestamp})\n{c.message}' for c in items) or 'No commits'

class Application:
    def __init__(self):self.repo=None
    def execute(self,line):
        try:
            args=shlex.split(line)
            if not args:return None
            cmd=args[0].upper();rest=args[1:]
            if cmd in ('EXIT','QUIT') and not rest:return '__EXIT__'
            if cmd=='INIT' and len(rest)==1:
                if self.repo is not None:return 'Repository already initialized'
                if not rest[0].strip():return 'Invalid args'
                self.repo=Repository(rest[0]);return f'Initialized repository.\nCurrent branch: main\nCurrent user: {rest[0]}'
            if self.repo is None:return 'Initialize first: INIT <user_name>'
            r=self.repo
            if cmd=='BRANCH' and len(rest)==1:
                if not rest[0].strip():return 'Invalid args'
                r.create_branch(rest[0]);return f'Created branch: {rest[0]}'
            if cmd=='SWITCH' and len(rest)==1:r.switch(rest[0]);return f'Switched to branch: {rest[0]}'
            if cmd=='COMMIT' and len(rest)==1 and rest[0].strip():
                c=r.commit(rest[0]);return f'[{r.branch} {c.hash}] {c.message}'
            if cmd=='MERGE' and len(rest)==1:
                c=r.merge(rest[0]);return f'[{r.branch} {c.hash}] {c.message}'
            if cmd=='LOG':
                if not rest:return show(r.log())
                if len(rest)==1 and rest[0] in ('--sort-by=date','--sort-by=author'):return show(r.log(rest[0].split('=',1)[1]))
            if cmd=='PATH' and len(rest)==2:
                p=r.path(*rest);return 'Path: '+' -> '.join(p) if p is not None else 'No path'
            if cmd=='ANCESTORS' and len(rest)==1:return show(r.ancestors(rest[0]))
            if cmd=='SEARCH' and len(rest)==1:
                author=rest[0].startswith('--author=');text=rest[0].split('=',1)[1] if author else rest[0]
                return show(r.search(text,author))
            return 'Invalid args'
        except ValueError as error:return str(error) if str(error).startswith(('Unknown','Branch','Cycle')) else 'Invalid args'

def main():
    app=Application()
    while True:
        try:line=input('mini-git> ')
        except (EOFError,KeyboardInterrupt):print();break
        result=app.execute(line)
        if result=='__EXIT__':break
        if result is not None:print(result)
if __name__=='__main__':main()
