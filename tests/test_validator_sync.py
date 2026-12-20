import asyncio, math, sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cao import ComputeUnitProcess, normalize_vector, softmax
from asynchronous_raft_consensus_engine import NodeRole, RaftNode
from signal_stream_decoder import decode_text_logic_stream
class Cao(unittest.TestCase):
    def test_softmax(self): self.assertAlmostEqual(sum(softmax([1,2,3])),1.0)
    def test_normalize(self): self.assertAlmostEqual(math.sqrt(sum(x*x for x in normalize_vector([3,4]))),1.0)
    def test_deterministic(self):
        a=ComputeUnitProcess("p"); b=ComputeUnitProcess("p")
        self.assertEqual(a.ingest_message("m",1,[.85,.15,.45,.2]),b.ingest_message("m",1,[.85,.15,.45,.2]))
        self.assertEqual(a.get_holographic_projection()["message_count"],1)
class Raft(unittest.TestCase):
    def test_heartbeat(self):
        n=RaftNode("A",["B"]); n.receive_heartbeat("B",3)
        self.assertEqual((n.current_term,n.leader_id,n.role),(3,"B",NodeRole.FOLLOWER))
    def test_single_node_election(self):
        n=RaftNode("A",[]); asyncio.run(n._start_election()); self.assertEqual(n.role,NodeRole.LEADER)
class Decoder(unittest.TestCase):
    def test_science(self): self.assertTrue(decode_text_logic_stream("acoustic hydrophone data")["LOGICAL_TRUTH_VALUE"])
    def test_myth(self): self.assertFalse(decode_text_logic_stream("lonely crying isolation")["LOGICAL_TRUTH_VALUE"])
    def test_mixed(self):
        r=decode_text_logic_stream("lonely acoustic data"); self.assertTrue(r["HUMAN_PROJECTION_DETECTED"]); self.assertFalse(r["LOGICAL_TRUTH_VALUE"])
if __name__=="__main__": unittest.main()
