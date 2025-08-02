from messages import Accept, Accepted, Prepare, Promise
from node_network import Node


class Acceptor(Node):
    def __init__(self, node_id, network, learner_id):
        super().__init__(node_id, network)
        self.promised_id = None
        self.accepted_id = None
        self.accepted_value = None
        self.learner_id = learner_id

        network.register(node_id, self.receive)

    async def receive(self, msg):
        if isinstance(msg, Prepare):
            self.log(f"Received prepare({msg.proposal_id})")
            if self.promised_id is None or msg.proposal_id > self.promised_id:
                self.promised_id = msg.proposal_id
                self.log(f"Sending promise({msg.proposal_id}, {self.accepted_value})")
                await self.network.send(
                    msg.proposer_id,
                    Promise(
                        to_proposer_id=msg.proposer_id,
                        from_acceptor_id=self.node_id,
                        promised_id=msg.proposal_id,
                        accepted_id=self.accepted_id,
                        accepted_value=self.accepted_value,
                    ),
                )

        elif isinstance(msg, Accept):
            self.log(f"Received accept({msg.proposal_id}, {msg.value})")
            if self.promised_id is None or msg.proposal_id >= self.promised_id:
                self.promised_id = msg.proposal_id
                self.accepted_id = msg.proposal_id
                self.accepted_value = msg.value
                self.log(f"Sending accepted({msg.proposal_id}, {msg.value})")
                await self.network.send(
                    self.learner_id,
                    Accepted(
                        from_acceptor_id=self.node_id,
                        proposal_id=msg.proposal_id,
                        value=msg.value,
                    ),
                )
