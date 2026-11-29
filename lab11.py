# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #For this one I'll first make a helper async func thats going to do the doublin and then make a list of tasks that will 
    #are about to use the function on every number in the list of numbers, then ill return all the results in the same orfer as the original list
    #with .gather.
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double(n):
        return n *2
    
    tasks = [double(num) for num in numbers]
    return await asyncio.gather(*tasks)



async def fastest(jobs):
    # Outline:
    # Ill first make a helper async function like in the previous problem in order to take in the values of the label and delay 
    # and use sleep on them. Then ill just make a list of tasks that will be ran after the await and return only the first task to finish
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def first(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [first(label, delay) for label, delay in jobs]

    for task in asyncio.as_completed(tasks):
        return await task


def echo_once(host, port, message):
    # Outline:
    # Just like in class ill first open the socket, then connect to it, the send the encoded message. After that ill recieve the reply with .recv
    #and return its encoded version
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket() as client:
        client.connect((host, port))
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()

def main():
    # Optional scratch space - try the async parts here, e.g.:
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    jobs = [("A", 0.06), ("B", 0.02), ("C", 0.04)]
    print(asyncio.run(fastest(jobs)))


if __name__ == "__main__":
    main()
