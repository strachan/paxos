from collections import defaultdict

from messages import Accepted
from node_network import Node


class Learner(Node):
    def __init__(self, node_id, network, acceptor_ids):
        super().__init__(node_id, network)
        self.acceptor_ids = acceptor_ids
        self.majority = (len(acceptor_ids) // 2) + 1

        # accepted[(proposal_id, value)] = set of acceptor_ids
        self.accepted = defaultdict(set)
        self.chosen = None

        network.register(node_id, self.receive)

    def check_consensus(self):
        return self.chosen

    async def receive(self, msg):
        if isinstance(msg, Accepted):
            self.log(f"Received accepted({msg.proposal_id}, {msg.value})")
            key = (msg.proposal_id, msg.value)
            self.accepted[key].add(msg.from_acceptor_id)

            if len(self.accepted[key]) >= self.majority and self.chosen is None:
                self.chosen = msg.value
                self.log(f"Value CHOSEN: {msg.value}")
