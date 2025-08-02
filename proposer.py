from messages import Accept, Prepare, Promise
from node_network import Node


class Proposer(Node):
    def __init__(self, node_id, network, acceptor_ids, value):
        super().__init__(node_id, network)
        self.proposal_id = 0
        self.acceptor_ids = acceptor_ids
        self.value_to_propose = value
        self.round_number = 0
        self.proposer_numeric_id = int(self.node_id[1:])

        self.promises = []
        self.majority = (len(acceptor_ids) // 2) + 1
        self.sent_accept = False

        network.register(node_id, self.receive)

    async def start(self):
        self.round_number += 1
        self.proposal_id = self.round_number * 10 + self.proposer_numeric_id
        prepare = Prepare(proposer_id=self.node_id, proposal_id=self.proposal_id)
        for aid in self.acceptor_ids:
            self.log(f"Sending prepare({self.proposal_id})")
            await self.network.send(aid, prepare)

    async def receive(self, msg):
        if isinstance(msg, Promise) and msg.to_proposer_id == self.node_id:
            self.log(
                f"Received promise({msg.to_proposer_id}, {msg.accepted_id}, {msg.accepted_value})"
            )
            self.promises.append(msg)

            if len(self.promises) >= self.majority and not self.sent_accept:
                accepted = [
                    (p.accepted_id, p.accepted_value)
                    for p in self.promises
                    if p.accepted_id is not None
                ]

                _, chosen_value = max(
                    accepted, key=lambda x: x[0], default=(None, self.value_to_propose)
                )

                accept_msg = Accept(
                    proposer_id=self.node_id,
                    proposal_id=self.proposal_id,
                    value=chosen_value,
                )
                for aid in self.acceptor_ids:
                    self.log(f"Sending accept({self.proposal_id}, {chosen_value})")
                    await self.network.send(aid, accept_msg)

                self.sent_accept = True
