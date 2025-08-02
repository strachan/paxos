import asyncio

from acceptor import Acceptor
from learner import Learner
from node_network import Network
from proposer import Proposer


async def run_paxos():
    network = Network(drop_rate=0.2)

    acceptor_ids = ["A1", "A2", "A3", "A4", "A5"]
    proposers_ids_values = [("P1", "alpha"), ("P2", "beta")]
    learner_id = "L1"

    learner = Learner(node_id=learner_id, network=network, acceptor_ids=acceptor_ids)

    acceptors = [
        Acceptor(node_id=aid, network=network, learner_id=learner_id)
        for aid in acceptor_ids
    ]

    proposers = [
        Proposer(
            node_id=proposer_id,
            network=network,
            acceptor_ids=acceptor_ids,
            value=value,
        )
        for proposer_id, value in proposers_ids_values
    ]

    # Start all proposers (may conflict)
    for proposer in proposers:
        asyncio.create_task(proposer.start())

    while True:
        if learner.check_consensus():
            break
        await asyncio.sleep(5)


if __name__ == "__main__":
    asyncio.run(run_paxos())
