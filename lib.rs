#[allow(unused)]
mod pb;

use pb::mydata::v1 as mydata;
use substreams_solana::pb::sf::solana::r#type::v1::Block;

const SYSTEM_PROGRAM: &str = "11111111111111111111111111111111";

#[substreams::handlers::map]
fn map_my_data(blk: Block) -> mydata::Transfers {
    let mut output = mydata::Transfers::default();

    for trx in blk.transactions() {
        for instruction in trx.walk_instructions() {
            if instruction.program_id().to_string() != SYSTEM_PROGRAM {
                continue;
            }

            let data = instruction.data();

            // System Program Transfer:
            // 4-byte instruction type (2), followed by 8-byte lamports.
            if data.len() < 12 {
                continue;
            }

            let instruction_type =
                u32::from_le_bytes(data[0..4].try_into().unwrap());

            if instruction_type != 2 {
                continue;
            }

            let amount =
                u64::from_le_bytes(data[4..12].try_into().unwrap());

            let accounts = instruction.accounts();

            if accounts.len() < 2 {
                continue;
            }

            output.transfers.push(mydata::Transfer {
                from: accounts[0].to_string(),
                to: accounts[1].to_string(),
                amount,
            });
        }
    }

    output
}
