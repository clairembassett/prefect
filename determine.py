from prefect import flow, task, get_run_logger
from sympy import isprime
import requests

@task
def get_number():
    num = requests.get('https://ids-sds.pods.uvarc.io/int/4')
    num = num.json()
    num = int(num['id'])
    return(num)

@task 
def determine_prime(number):
    if prime(number):
        logger = get_run_logger()
        logger.info(f"{number} is a prime number")

    else: 
        logger = get_run_logger()
        logger.info(f"{number} is not a prime number")



@flow
def determine_price_flow():
    number = get_number()
    determine_prime(number)


if __name__ == "__main__":
    determine_price_flow().serve(name="scheduled-prime", cron="* * * * *")