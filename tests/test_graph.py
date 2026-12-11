import ast
import unittest
from pathlib import Path
from algorithms import merge_sort,shortest_path
from repository import Repository
from main import Application

class MiniGitTests(unittest.TestCase):
    def setUp(self):
        self.r=Repository('강준권');self.a=self.r.commit('First note');self.r.create_branch('feature')
        self.r.switch('feature');self.b=self.r.commit('Add LOGIN feature');self.r.switch('main');self.c=self.r.commit('Add payment');self.d=self.r.merge('feature')
    def test_topology_all_branches_and_merge(self):
        nodes=self.r.log();position={n.hash:i for i,n in enumerate(nodes)}
        self.assertEqual(len(nodes),4);self.assertEqual(len(self.d.parents),2)
        for node in nodes:
            for parent in node.parents:self.assertLess(position[parent],position[node.hash])
    def test_path_tie_and_reverse(self):
        self.assertEqual(self.r.path(self.a.hash,self.d.hash),[self.a.hash,self.b.hash,self.d.hash])
        self.assertEqual(self.r.path(self.d.hash,self.a.hash),[self.d.hash,self.b.hash,self.a.hash])
        self.assertEqual(self.r.path(self.a.hash,self.a.hash),[self.a.hash])
        self.assertIsNone(shortest_path({'a':[],'b':[]},'a','b'))
    def test_ancestors_and_index(self):
        self.assertEqual({c.hash for c in self.r.ancestors(self.d.hash)},{self.a.hash,self.b.hash,self.c.hash})
        self.assertEqual(self.r.search('login'),[self.b]);self.assertEqual(self.r.search('log'),[])
        self.assertEqual(len(self.r.search('강준권',True)),4)
        class NoScan(dict):
            def __iter__(self):raise AssertionError('full scan forbidden')
            def values(self):raise AssertionError('full scan forbidden')
        self.r.commits=NoScan(self.r.commits);self.assertEqual(self.r.search('LOGIN'),[self.b])
    def test_sort_and_stability(self):
        items=[('b',1),('a',2),('b',3),('a',4)]
        self.assertEqual(merge_sort(items,lambda v:v[0]),[('a',2),('a',4),('b',1),('b',3)])
        self.assertEqual(self.r.log('date'),[self.a,self.b,self.c,self.d])
    def test_unknown_inputs_and_session_ids(self):
        app=Application();self.assertIn('Initialize',app.execute('LOG'));app.execute('init "강 준권"');app.execute('commit "two words"')
        self.assertIn('two words',app.execute('log'));self.assertEqual(app.execute('switch missing'),'Unknown branch: missing')
        self.assertEqual(app.execute('path no no'),'Unknown commit: no');self.assertEqual(app.execute('LOG --sort-by=no'),'Invalid args')
        self.assertEqual(app.execute('COMMIT "'),'Invalid args');self.assertEqual(app.execute('QUIT'),'__EXIT__')
        self.assertEqual(len({self.r.commit(str(i)).hash for i in range(1000)}),1000)
    def test_no_sort_api(self):
        for path in Path('.').glob('*.py'):
            for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
                if isinstance(node,ast.Call):
                    if isinstance(node.func,ast.Name):self.assertNotEqual(node.func.id,'sorted')
                    if isinstance(node.func,ast.Attribute):self.assertNotEqual(node.func.attr,'sort')
if __name__=='__main__':unittest.main()
