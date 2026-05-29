#!/usr/bin/env python3
import sys

def data():
    clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
               'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
               'elon@paypal.com', 'jessica@gmail.com']
    participants = ['walter@heisenberg.com', 'vasily@mail.ru',
                    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
                    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
    recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']
    return clients, participants, recipients

def to_set(lst):
    return set(lst)

def call_center_list(clients, participants, recipients):
    return sorted(to_set(clients) - to_set(recipients))

def potential_clients_list(clients, participants, recipients):
    return sorted(to_set(participants) - to_set(clients))

def loyalty_program_list(clients, participants, recipients):
    return sorted(to_set(clients) - to_set(participants))

def solve(task):
    clients, participants, recipients = data()
    if task == 'call_center':
        res = call_center_list(clients, participants, recipients)
    elif task == 'potential_clients':
        res = potential_clients_list(clients, participants, recipients)
    elif task == 'loyalty_program':
        res = loyalty_program_list(clients, participants, recipients)
    else:
        raise Exception('Invalid task')
    for email in res:
        print(email)

def main():
    if len(sys.argv) != 2:
        return
    solve(sys.argv[1])

if __name__ == '__main__':
    main()
