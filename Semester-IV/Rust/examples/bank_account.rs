// NOT EXECUTED in this environment: rustc/cargo are unavailable.
#[derive(Debug, PartialEq)]
enum AccountError {
    ZeroAmount,
    InsufficientFunds,
    BalanceOverflow,
}

#[derive(Debug)]
struct BankAccount {
    owner: String,
    balance_minor: u64,
}

impl BankAccount {
    fn new(owner: impl Into<String>) -> Self {
        Self { owner: owner.into(), balance_minor: 0 }
    }

    fn deposit(&mut self, amount: u64) -> Result<(), AccountError> {
        if amount == 0 {
            return Err(AccountError::ZeroAmount);
        }
        self.balance_minor = self.balance_minor
            .checked_add(amount)
            .ok_or(AccountError::BalanceOverflow)?;
        Ok(())
    }

    fn withdraw(&mut self, amount: u64) -> Result<(), AccountError> {
        if amount == 0 {
            return Err(AccountError::ZeroAmount);
        }
        if amount > self.balance_minor {
            return Err(AccountError::InsufficientFunds);
        }
        self.balance_minor -= amount;
        Ok(())
    }
}

fn main() -> Result<(), AccountError> {
    let mut account = BankAccount::new("Aditi");
    account.deposit(5_000)?;
    account.withdraw(750)?;
    println!("{}: {}", account.owner, account.balance_minor);
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn withdrawal_changes_balance() {
        let mut account = BankAccount::new("Test");
        account.deposit(1_000).unwrap();
        account.withdraw(250).unwrap();
        assert_eq!(account.balance_minor, 750);
    }

    #[test]
    fn insufficient_funds_does_not_mutate_balance() {
        let mut account = BankAccount::new("Test");
        account.deposit(100).unwrap();
        assert_eq!(account.withdraw(101), Err(AccountError::InsufficientFunds));
        assert_eq!(account.balance_minor, 100);
    }
}
