"""Presentation controls for the public Scripture BI site."""

import streamlit as st


def view_chart(figure, **kwargs):
    config = dict(kwargs.pop("config", {}))
    hidden = config.get("modeBarButtonsToRemove", [])
    config["modeBarButtonsToRemove"] = [*hidden, "toImage"]
    return st.plotly_chart(figure, config=config, **kwargs)


def disable_player_download():
    st.html(
        """<script>
        if (!document.documentElement.hasAttribute('data-scripture-video-viewer')) {
            document.documentElement.setAttribute('data-scripture-video-viewer', '');
            const configure = () => {
                for (const video of document.querySelectorAll('[data-testid="stVideo"] video, video[data-testid="stVideo"]')) {
                    video.controlsList?.add('nodownload');
                }
            };
            configure();
            new MutationObserver(configure).observe(document.body, {childList:true, subtree:true});
        }
        </script>""",
        unsafe_allow_javascript=True,
    )
