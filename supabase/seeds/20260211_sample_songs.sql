-- Seed data for Khmer songs
-- Database: AOKhmer
-- Purpose: Sample data for development and demos
-- Songs: Classic Khmer music from the Golden Age (1960s-1970s)

-- Song 1: Champa Battambang
INSERT INTO public.songs (
    id,
    title,
    title_khmer,
    artist,
    artist_khmer,
    lyrics,
    lyrics_khmer,
    pronunciation_guide,
    meaning_overview,
    cultural_context,
    era,
    genre,
    difficulty_level,
    is_published,
    view_count,
    created_at,
    updated_at
) VALUES (
    '11111111-1111-1111-1111-111111111111',
    'Champa Battambang',
    'ចំប៉ាបាត់ដំបង',
    'Sinn Sisamouth',
    'ស៊ីន ស៊ីសាមុត',
    'Champa Battambang, city of my heart
    Where the love of my life lives
    Every night I dream of you
    Champa Battambang, beautiful city',
    'ចំប៉ាបាត់ដំបង ទីក្រុងនៃចិត្តខ្ញុំ
    ដែលស្នេហ៍ជីវិតខ្ញុំរស់នៅទីនេះ
    រាល់យប់ខ្ញុំសុំអ្នក
    ចំប៉ាបាត់ដំបង ទីក្រុងស្រស់ស្អាត',
    'champa battambang: city of flowers
     reference to Battambang''s beauty',
    'A romantic tribute to Battambang city, known as the "City of Flowers". Sinn Sisamouth was the King of Khmer Music and wrote many love songs about Cambodian cities.',
    'Battambang is Cambodia''s second-largest city and was a cultural hub during the Golden Age. This song represents the romantic music style of the 1960s.',
    '1960s',
    'Romantic',
    2,
    true,
    1523,
    NOW(),
    NOW()
);

-- Song 2: Saranam Nokor
INSERT INTO public.songs (
    id,
    title,
    title_khmer,
    artist,
    artist_khmer,
    lyrics,
    lyrics_khmer,
    meaning_overview,
    cultural_context,
    era,
    genre,
    difficulty_level,
    is_published,
    view_count,
    created_at,
    updated_at
) VALUES (
    '22222222-2222-2222-2222-222222222222',
    'Saranam Nokor',
    'សរសាណ៍នគរ',
    'Ros Serey Sothea',
    'រស សេរីសោភ៎',
    'Saranam nokor, you beautiful country
    Land of our ancestors, land of gold
    Saranam nokor, we love you
    Cambodia, our motherland forever',
    'សរសាណ៍នគរ ប្រទេសល្អរបស់យើង
    ដីបុព្វកាលរបស់ពុកមេត្តា
    សរសាណ៍នគរ យើងស្នេហ៍អ្នក
    កម្ពុជា មេទេសរបស់យើងរហូតដើម',
    'A patriotic song celebrating Cambodia as the "Beautiful Country". The title literally means "Beautiful Country" in Khmer.',
    'One of the most famous patriotic songs of the Golden Age. Ros Serey Sothea was known as the "Queen of Khmer Music" and sang both romantic and patriotic songs.',
    '1960s',
    'Patriotic',
    1,
    true,
    2341,
    NOW(),
    NOW()
);

-- Song 3: Moni Mekar
INSERT INTO public.songs (
    id,
    title,
    title_khmer,
    artist,
    artist_khmer,
    lyrics,
    lyrics_khmer,
    meaning_overview,
    cultural_context,
    era,
    genre,
    difficulty_level,
    is_published,
    view_count,
    created_at,
    updated_at
) VALUES (
    '33333333-3333-3333-3333-333333333333',
    'Moni Mekar',
    'មូលីមេកា',
    'Sinn Sisamouth',
    'ស៊ីន ស៊ីសាមុត',
    'Flower bracelet, beautiful flower
    Given to me by my beloved
    I keep it as treasure
    Moni Mekar, memory of love',
    'មូលីមេកា ផ្កាល្អ
    បានពីនាងខ្ញុំ
    ខ្ញុំរក្សាទុកជាទ្រព្យ
    មូលីមេកា ការចងចាំស្នេហ៍',
    '"Flower Bracelet" - a song about a romantic gift that symbolizes love and remembrance.',
    'A classic romantic song that became an anthem for young lovers in Cambodia. The "flower bracelet" (moni mekar) is a traditional Khmer gift.',
    '1970s',
    'Romantic',
    2,
    true,
    1892,
    NOW(),
    NOW()
);

-- Song 4: Prom Tep Roat
INSERT INTO public.songs (
    id,
    title,
    title_khmer,
    artist,
    artist_khmer,
    lyrics,
    lyrics_khmer,
    meaning_overview,
    cultural_context,
    era,
    genre,
    difficulty_level,
    is_published,
    view_count,
    created_at,
    updated_at
) VALUES (
    '44444444-4444-4444-4444-444444444444',
    'Prom Tep Roat',
    'ព្រះតេព្រះរាត្រី',
    'Chhem Sour',
    'ឆាម សូរ',
    'Royal moonlit night, beautiful night
    Under the moonlight, I think of you
    Royal moon, guide my love
    To the one I long for',
    'ព្រះតេព្រះរាត្រី រាត្រីស្អាត
    ក្រោមព្រះចន្រ្ទា ខ្ញុំគិតអំពីអ្នក
    ព្រះតេព្រះរាត្រី ប្រមូលស្នេហ៍ខ្ញុំ
    ទៅអ្នកដែលខ្ញុំសង្កេន',
    '"Royal Moonlit Night" - a romantic song evoking the beauty of moonlight in Khmer culture.',
    'This song exemplifies the romantic ballads popular in the 1960s-1970s. Khmer songs often reference natural beauty (moonlight, flowers) as metaphors for love.',
    '1960s',
    'Romantic Ballad',
    3,
    true,
    1456,
    NOW(),
    NOW()
);

-- Song 5: Chet Chet Chong
INSERT INTO public.songs (
    id,
    title,
    title_khmer,
    artist,
    artist_khmer,
    lyrics,
    lyrics_khmer,
    meaning_overview,
    cultural_context,
    era,
    genre,
    difficulty_level,
    is_published,
    view_count,
    created_at,
    updated_at
) VALUES (
    '55555555-5555-5555-5555-555555555555',
    'Chet Chet Chong',
    'ចេត ចេតឆុង',
    'In Yamin',
    'អ៊ីយ៉ាមិន',
    'Slowly, slowly sinking
    Into the ocean of your love
    My heart follows you
    Chet Chet Chong, love takes me',
    'យឺត យឺត ឆុង
    ចូលទៅក្នុងសមុទ្រស្នេហ៍របស់អ្នក
    បេតុងខ្ញុំតាមអ្នក
    ចេត ចេតឆុង ស្នេហ៍ចាប់ខ្ញុំ',
    '"Slowly Sinking" - a metaphor for falling deeply in love.',
    'In Yamin was known for his emotional ballads. The song uses the imagery of slowly sinking to describe the gradual but inevitable nature of falling in love.',
    '1970s',
    'Ballad',
    3,
    true,
    1876,
    NOW(),
    NOW()
);

-- Update sequence (PostgreSQL will handle UUIDs, this is for reference)
-- SELECT setval('songs_id_seq', 5, true);
