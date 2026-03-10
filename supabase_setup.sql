-- Create a table for debate rules (RAG)
CREATE TABLE IF NOT EXISTS debate_rules (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    rule_name TEXT NOT NULL,
    rule_content TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Create a table for debate history
CREATE TABLE IF NOT EXISTS debate_history (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    topic TEXT NOT NULL,
    history JSONB NOT NULL,
    winner TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Initial global rules
INSERT INTO debate_rules (rule_name, rule_content) VALUES 
('Global Prompt', 'Dono AI full-on Hinglish mein ladenge, English-Thumka mix mandatory. Har turn mein kam se kam 2-3 solid gaaliya daalni hai. Sex, sux, chudai, lund, chut, pelna, thokna – yeh sab topics naturally aana chahiye. Character kabhi bhi mat todna.')
ON CONFLICT DO NOTHING;
