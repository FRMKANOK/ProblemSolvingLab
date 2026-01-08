import streamlit as st

# ---------- Page Config ----------
st.set_page_config(
    page_title="Music Playlist",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
.block {
    background: #ffffff;
    padding: 28px;
    border-radius: 20px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.06);
    margin-bottom: 24px;
}
.song-active {
    color: #6C63FF;
    font-weight: 700;
    font-size: 18px;
    margin-bottom: 10px;
}
.playlist-row {
    padding: 10px 0;
    border-bottom: 1px solid #eee;
}
.playlist-row:last-child {
    border-bottom: none;
}
.control-btn {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------- Song ----------
class Song:
    def __init__(self, title, artist, file):
        self.title = title
        self.artist = artist
        self.file = file
        self.next = None

    def __str__(self):
        return f"{self.title} — {self.artist}"

# ---------- Playlist ----------
class Playlist:
    def __init__(self):
        self.head = None
        self.current_song = None
        self.length = 0

    def add_song(self, title, artist, file):
        new = Song(title, artist, file)
        if not self.head:
            self.head = new
            self.current_song = new
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new
        self.length += 1

    def remove_song(self, target):
        if not self.head:
            return

        if self.head == target:
            self.head = self.head.next
            self.current_song = self.head
            self.length -= 1
            return

        prev = self.head
        cur = self.head.next
        while cur:
            if cur == target:
                prev.next = cur.next
                if self.current_song == cur:
                    self.current_song = cur.next or self.head
                self.length -= 1
                return
            prev = cur
            cur = cur.next

    def songs(self):
        cur, out = self.head, []
        while cur:
            out.append(cur)
            cur = cur.next
        return out

    def next_song(self):
        if self.current_song and self.current_song.next:
            self.current_song = self.current_song.next

    def prev_song(self):
        if self.current_song == self.head:
            return
        cur = self.head
        while cur.next != self.current_song:
            cur = cur.next
        self.current_song = cur

# ---------- Session ----------
if "playlist" not in st.session_state:
    st.session_state.playlist = Playlist()

pl = st.session_state.playlist

# ---------- UI ----------
st.title("🎵 Music Playlist")

left, right = st.columns([1.1, 2.9])

# ---------- Add Song ----------
with left:
    with st.expander("➕ Add Song", expanded=True):
        title = st.text_input("Song title")
        artist = st.text_input("Artist")
        file = st.file_uploader("Audio file", type=["mp3", "wav"])

        if st.button("Add Song", use_container_width=True):
            if title and artist and file:
                pl.add_song(title, artist, file)
                st.rerun()
            else:
                st.warning("Fill all fields")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Player ----------
with right:
    st.subheader("🎧 Now Playing")

    if pl.current_song:
        st.markdown(
            f"<div class='song-active'>🎵 {pl.current_song}</div>",
            unsafe_allow_html=True
        )
        st.audio(pl.current_song.file, autoplay=True)
    else:
        st.info("No song selected")

    # ---- Controls (centered) ----
    l, c, r = st.columns([1, 2, 1])
    with c:
        b1, b2 = st.columns(2)
        with b1:
            if st.button("⏮️", use_container_width=True):
                pl.prev_song()
                st.rerun()
        with b2:
            if st.button("⏭️", use_container_width=True):
                pl.next_song()
                st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    # ---------- Playlist ----------
    st.subheader("📃 Playlist")

    for i, s in enumerate(pl.songs()):
        col1, col2 = st.columns([6, 1])

        with col1:
            label = str(s)
            if s == pl.current_song:
                label = f"▶ {label}"
            if st.button(label, key=f"play_{i}", use_container_width=True):
                pl.current_song = s
                st.rerun()

        with col2:
            if st.button("🗑️", key=f"del_{i}", use_container_width=True):
                pl.remove_song(s)
                st.rerun()

    st.caption(f"🎶 Total songs: {pl.length}")
    st.markdown("</div>", unsafe_allow_html=True)
