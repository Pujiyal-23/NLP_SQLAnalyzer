def generate_sql(user_input):

    text = user_input.lower()

    if "all employees" in text:
        return "SELECT * FROM employees;"

    elif "count" in text:
        return "SELECT COUNT(*) FROM employees;"

    elif "salary greater than" in text:

        amount = text.split("salary greater than")[1].strip()

        return f"""
        SELECT * FROM employees
        WHERE salary > {amount};
        """

    elif "employee names" in text:
        return "SELECT name FROM employees;"

    else:
        return "Query Not Supported"