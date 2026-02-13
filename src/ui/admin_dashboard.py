"""
Admin Dashboard - Raw Lyrics Ingestion

Minimal web interface for lyrics entry and review.
"""

import os

import solara
from solara.hooks import use_state

# Configure Solara
solara.settings.base.head_html = """
<style>
:root {
    --primary: #EBCB00;
    --secondary: #374C57;
    --accent: #E20263;
    --text: #A29E98;
    --background: #1a1a2e;
    --surface: #16213e;
}

body {
    background-color: var(--background);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

.solara-button-primary {
    background-color: var(--primary) !important;
    color: var(--secondary) !important;
}

.solara-button-secondary {
    background-color: var(--secondary) !important;
    color: white !important;
}

input, textarea {
    background-color: var(--surface) !important;
    border: 1px solid var(--secondary) !important;
    color: white !important;
}

.card {
    background-color: var(--surface) !important;
    border-radius: 8px;
    padding: 16px;
    margin: 8px;
}
</style>
"""


# State management
class LyricsState:
    """State for lyrics entry form."""

    def __init__(self):
        self.title_khmer = ""
        self.artist = ""
        self.era = ""
        self.lyrics_khmer = ""
        self.processed = False
        self.processing = False
        self.error = None
        self.success = False


@solara.component
def LyricsEntryForm():
    """Form for entering new lyrics."""
    state = use_state(lambda: LyricsState())

    with solara.Column():
        solara.Title("📝 Add New Lyrics")

        # Title (Khmer)
        solara.InputText(
            value=state.title_khmer,
            on_value=lambda v: state.update(title_khmer=v),
            label="Title (Khmer)",
            placeholder="Enter song title in Khmer script",
            style={"width": "100%"},
        )

        # Artist
        solara.InputText(
            value=state.artist,
            on_value=lambda v: state.update(artist=v),
            label="Artist",
            placeholder="Enter artist name",
            style={"width": "100%"},
        )

        # Era
        solara.Select(
            value=state.era,
            on_value=lambda v: state.update(era=v),
            label="Era",
            options=["1960s", "1970s", "1980s", "1990s", "2000s"],
            style={"width": "100%"},
        )

        # Lyrics textarea
        solara.Markdown("### Lyrics (Khmer)")
        solara.Textarea(
            value=state.lyrics_khmer,
            on_value=lambda v: state.update(lyrics_khmer=v),
            placeholder="Paste Khmer lyrics here...",
            rows=15,
            style={"width": "100%", "font-family": "monospace"},
        )

        # Buttons
        with solara.Row():
            solara.Button(
                "🧠 Process with Gemini",
                on_click=lambda: process_with_gemini(state),
                loading=state.processing,
                disabled=state.processing or not state.lyrics_khmer,
                style={"background-color": "#EBCB00", "color": "#374C57"},
            )

            solara.Button(
                "💾 Save to Database",
                on_click=lambda: save_to_db(state),
                disabled=not state.processed,
                style={"background-color": "#374C57", "color": "white"},
            )

        # Error display
        if state.error:
            solara.Error(state.error)

        # Success display
        if state.success:
            solara.Success("Lyrics saved successfully!")


@solara.component
def LyricsList():
    """List all lyrics with search/filter."""
    lyrics, set_lyrics = use_state(lambda: [])
    search, set_search = use_state("")
    filter_status, set_filter_status = use_state("all")

    with solara.Column():
        solara.Title("📚 Your Lyrics")

        # Search and filter
        with solara.Row():
            solara.InputText(
                value=search,
                on_value=set_search,
                placeholder="Search lyrics...",
                style={"flex": 1},
            )

            solara.Select(
                value=filter_status,
                on_value=set_filter_status,
                label="Status",
                options=["all", "IMPORTED", "PROCESSING", "REVIEW", "LOCKED"],
                style={"width": "200px"},
            )

        # Filtered lyrics
        filtered = [
            l
            for l in lyrics
            if (not search or search.lower() in l.get("title_khmer", "").lower())
            and (filter_status == "all" or l.get("status") == filter_status)
        ]

        # Display lyrics
        for lyric in filtered[:50]:  # Limit display
            with solara.Card():
                with solara.Column():
                    solara.Markdown(f"### {lyric.get('title_khmer', 'Untitled')}")
                    solara.Text(f"Artist: {lyric.get('artist', 'Unknown')}")
                    solara.Text(f"Era: {lyric.get('era', 'Unknown')}")
                    solara.Text(f"Status: {lyric.get('status', 'Unknown')}")

                    if lyric.get("quality_score"):
                        solara.Text(f"Quality: {lyric['quality_score']:.2%}")

                    with solara.Row():
                        solara.Button("View", on_click=lambda: view_lyrics(lyric["id"]))
                        solara.Button("Edit", on_click=lambda: edit_lyrics(lyric["id"]))
                        solara.Button(
                            "Delete", on_click=lambda: delete_lyrics(lyric["id"])
                        )


@solara.component
def VocabularyDisplay():
    """Display extracted vocabulary for a song."""
    lyrics_id, set_lyrics_id = use_state("")
    vocabulary, set_vocabulary = use_state([])

    with solara.Column():
        solara.Title("📖 Vocabulary")

        solara.InputText(
            value=lyrics_id,
            on_value=set_lyrics_id,
            placeholder="Enter lyrics ID",
            style={"width": "100%"},
        )

        solara.Button(
            "Load Vocabulary",
            on_click=lambda: load_vocabulary(lyrics_id, set_vocabulary),
            disabled=not lyrics_id,
        )

        # Display vocabulary
        for i, item in enumerate(vocabulary):
            with solara.Card():
                solara.Markdown(
                    f"**{i + 1}. {item.get('word_km', '')}** ({item.get('romanization', '')})"
                )
                solara.Text(f"Definition: {item.get('definition', '')}")
                solara.Text(f"Part of Speech: {item.get('part_of_speech', '')}")
                if item.get("usage_context"):
                    solara.Text(f"Context: {item['usage_context']}")


@solara.component
def Dashboard():
    """Main dashboard component."""
    with solara.Column(style={"max-width": "800px", "margin": "0 auto"}):
        solara.Title("🎵 KLM Lyrics Manager")
        solara.Markdown("*Raw lyrics ingestion and management*")

        with solara.Tabs():
            with solara.Tab("Add New"):
                LyricsEntryForm()

            with solara.Tab("Your Lyrics"):
                LyricsList()

            with solara.Tab("Vocabulary"):
                VocabularyDisplay()

            with solara.Tab("Settings"):
                SettingsPanel()


@solara.component
def SettingsPanel():
    """Settings and configuration panel."""
    with solara.Column():
        solara.Title("⚙️ Settings")

        # API status
        solara.Markdown("### API Status")
        solara.Text(
            "Gemini API: Connected"
            if os.getenv("GEMINI_API_KEY")
            else "Gemini API: Not configured"
        )
        solara.Text(
            "Supabase: Connected"
            if os.getenv("SUPABASE_URL")
            else "Supabase: Not configured"
        )

        # Brand colors reference
        solara.Markdown("### Brand Colors")
        solara.Text("Mekong Gold: #EBCB00")
        solara.Text("Deep Teal: #374C57")
        solara.Text("Electric Magenta: #E20263")
        solara.Text("Stone Grey: #A29E98")


# Helper functions
async def process_with_gemini(state):
    """Process lyrics with Gemini API."""
    state.update(processing=True, error=None)

    try:
        from src.services.gemini import get_gemini_service

        gemini = get_gemini_service()

        # Create lyrics object
        lyrics_data = {
            "title_khmer": state.title_khmer,
            "artist": state.artist,
            "era": state.era,
            "lyrics_khmer": state.lyrics_khmer,
            "lyrics_roman": "",
            "lyrics_english": "",
        }

        # Romanize
        roman_result = await gemini.romanize(
            lyrics_data["title_khmer"],
            lyrics_data["artist"],
            lyrics_data["lyrics_khmer"],
        )

        # Translate
        trans_result = await gemini.translate(
            lyrics_data["title_khmer"],
            lyrics_data["artist"],
            lyrics_data["lyrics_khmer"],
        )

        # Extract vocabulary
        vocab_result = await gemini.extract_vocab(
            lyrics_data["lyrics_khmer"], roman_result.get("lyrics_roman", "")
        )

        # Update state with results
        state.update(
            processed=True,
            processing=False,
            lyrics_roman=roman_result.get("lyrics_roman", ""),
            lyrics_english=trans_result.get("lyrics_english", ""),
            vocabulary=vocab_result.get("vocabulary", []),
        )

    except Exception as e:
        state.update(error=str(e), processing=False)


async def save_to_db(state):
    """Save processed lyrics to database."""
    state.update(processing=True, error=None)

    try:
        from src.services.supabase import get_supabase

        supabase = get_supabase()

        # Get current user (simplified)
        user_id = "demo-user"  # Replace with actual auth

        data = {
            "title_khmer": state.title_khmer,
            "artist": state.artist,
            "era": state.era,
            "lyrics_khmer": state.lyrics_khmer,
            "lyrics_roman": getattr(state, "lyrics_roman", ""),
            "lyrics_english": getattr(state, "lyrics_english", ""),
            "source_type": "dashboard",
            "status": "REVIEW",
            "owner_id": user_id,
        }

        result = supabase.table("lyrics_raw").insert(data).execute()

        # Save vocabulary
        if hasattr(state, "vocabulary") and state.vocabulary:
            vocab_records = []
            for i, item in enumerate(state.vocabulary):
                vocab_records.append(
                    {
                        "lyrics_id": result.data[0]["id"],
                        "owner_id": user_id,
                        "word_km": item.get("word_km"),
                        "romanization": item.get("romanization"),
                        "definition": item.get("definition"),
                        "part_of_speech": item.get("part_of_speech"),
                        "usage_context": item.get("usage_context"),
                        "order_index": i + 1,
                        "gemini_confidence": item.get("confidence"),
                    }
                )

            supabase.table("lyrics_vocab").insert(vocab_records).execute()

        state.update(success=True, processing=False)

        # Clear form after delay
        import asyncio

        asyncio.create_task(clear_form_after_delay(state))

    except Exception as e:
        state.update(error=str(e), processing=False)


async def clear_form_after_delay(state):
    """Clear form after successful save."""
    import asyncio

    await asyncio.sleep(2)
    state.update(
        title_khmer="",
        artist="",
        era="",
        lyrics_khmer="",
        lyrics_roman="",
        lyrics_english="",
        processed=False,
        success=False,
    )


def view_lyrics(lyrics_id: str):
    """View single lyrics."""
    # TODO: Implement
    print(f"View lyrics: {lyrics_id}")


def edit_lyrics(lyrics_id: str):
    """Edit lyrics."""
    # TODO: Implement
    print(f"Edit lyrics: {lyrics_id}")


def delete_lyrics(lyrics_id: str):
    """Delete lyrics."""
    # TODO: Implement
    print(f"Delete lyrics: {lyrics_id}")


def load_vocabulary(lyrics_id: str, set_vocabulary):
    """Load vocabulary for lyrics."""
    # TODO: Implement
    print(f"Load vocabulary: {lyrics_id}")


if __name__ == "__main__":
    solara.run(Dashboard)
