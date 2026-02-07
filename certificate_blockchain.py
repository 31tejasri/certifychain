import hashlib
import datetime

class Block:
    def __init__(self, index, timestamp, certificate_data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.certificate_data = certificate_data
        self.previous_hash = previous_hash
        self.hash = self.generate_hash()

    def generate_hash(self):
        data = f"{self.index}{self.timestamp}{self.certificate_data}{self.previous_hash}"
        return hashlib.sha256(data.encode()).hexdigest()


class CertificateBlockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_certificate(self, certificate_data):
        new_block = Block(
            index=len(self.chain),
            timestamp=datetime.datetime.now(),
            certificate_data=certificate_data,
            previous_hash=self.get_latest_block().hash
        )
        self.chain.append(new_block)
        print("✅ Certificate added to blockchain")

    def verify_certificate(self, certificate_id):
        for block in self.chain:
            if certificate_id in block.certificate_data:
                return block
        return None

    def display_blockchain(self):
        for block in self.chain:
            print("\n----------------------------")
            print(f"Block Index   : {block.index}")
            print(f"Timestamp     : {block.timestamp}")
            print(f"Certificate   : {block.certificate_data}")
            print(f"Hash          : {block.hash}")
            print(f"Previous Hash : {block.previous_hash}")


# -------- Main Program --------
blockchain = CertificateBlockchain()

while True:
    print("\n===== Certificate Blockchain Menu =====")
    print("1. Add Certificate")
    print("2. Verify Certificate")
    print("3. Display Blockchain")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        student_name = input("Enter Student Name: ")
        certificate_id = input("Enter Certificate ID: ")
        course = input("Enter Course Name: ")

        certificate_data = f"Student: {student_name}, ID: {certificate_id}, Course: {course}"
        blockchain.add_certificate(certificate_data)

    elif choice == "2":
        cert_id = input("Enter Certificate ID to verify: ")
        result = blockchain.verify_certificate(cert_id)

        if result:
            print("✅ Certificate VERIFIED")
            print("Certificate Details:", result.certificate_data)
        else:
            print("❌ Certificate NOT FOUND")

    elif choice == "3":
        blockchain.display_blockchain()

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("❌ Invalid choice")
